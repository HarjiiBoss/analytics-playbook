#!/usr/bin/env python3
"""
profile_data.py

Profiles one table before any cleaning (Playbook Phase 1 → Step 2, Profile the Dataset): what each
column holds, how much of it is blank, and its most common values. It needs DuckDB
(new_project.py --sql-engine duckdb).

In the loading notebook, on a table already loaded:

    from profile_data import profile_table
    profile_table(con, "raw_orders", private=["customer_name"])

Or from the project folder:

    python3 tools/profile_data.py data/raw/orders.csv
    python3 tools/profile_data.py raw_orders --db data/processed/shop.duckdb
    python3 tools/profile_data.py data/raw/orders.csv --name orders --private customer_name phone

It saves two tables in outputs/ (with --name orders: p1_profile_orders_columns.csv, and so on):

  p1_profile_columns.csv   One row per column: type, rows, blank (missing, empty or only spaces),
                           distinct values, the share of non-blank values that read as a number and,
                           where most do, the minimum, median and maximum. rows_at_max and next_max
                           show a code for "missing": a maximum of 999 held by 8,097 rows, with 65 as
                           the next value down, is a code and not a measurement (the same for the
                           minimum). Typed date columns also have a first and last date.
  p1_profile_values.csv    The ten most common values of a column that occur more than once, with their row counts.

It also prints how many rows are exact copies of another row.

Personal data: outputs/ is published, so values are shown only where they are categories or
measurements. A column gets counts only, with no value, minimum or maximum, when:
  - it is text with more than 50 distinct values, or with fewer than two rows per value (names,
    emails, addresses, free text);
  - over 95% of its values are different, as in an ID column (numbers with decimals are kept, as
    measurements);
  - it holds whole numbers of 8 or more digits, such as phone, account and card numbers;
  - it is listed in private.
These are rules of thumb: look at both tables before committing them, and list in private any
column that should not be there.

What it cannot do: it does not know what a column means. Check documented ranges and codes,
groups (by year or by file) and dates (check_dates_sql) in the project's own SQL.
"""

import argparse
import sys
from pathlib import Path

import duckdb

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"
MAX_CATEGORIES = 50          # a text column with more distinct values is not a list of categories
TOP_VALUES = 10
MOSTLY_NUMBERS = 50          # per cent of values that read as numbers before min, median and max are shown
LONG_NUMBER = 1e7            # 8 digits or more
MOSTLY_DIFFERENT = 0.95      # a few repeated rows do not stop an ID column being an ID column
DATE_TYPES = ("DATE", "TIMESTAMP")


def quoted(name):
    """A table or column name in double quotes, so spaces and reserved words are safe."""
    return '"' + name.replace('"', '""') + '"'


def profile_column(con, table, column, kind, private):
    """One row for the columns table, and whether the column's values may be shown."""
    # Every column is read as trimmed text, so raw text and typed tables are treated the same way.
    # isfinite drops the words "nan" and "inf", which would otherwise read as numbers.
    row = con.execute(f"""
        WITH v AS (SELECT NULLIF(TRIM(CAST({quoted(column)} AS VARCHAR)), '') AS x FROM {quoted(table)}),
             n AS (SELECT x, CASE WHEN isfinite(TRY_CAST(x AS DOUBLE)) THEN TRY_CAST(x AS DOUBLE) END AS num FROM v)
        SELECT COUNT(*) AS rows, COUNT(*) - COUNT(x) AS blank, COUNT(DISTINCT x) AS distinct_values,
               COUNT(num) AS numbers, MIN(num) AS min, MEDIAN(num) AS median, MAX(num) AS max,
               COUNT(*) FILTER (WHERE num <> trunc(num)) AS fractions
        FROM n
    """).df().iloc[0]
    filled = int(row["rows"] - row["blank"])
    numeric_pct = 100 * row["numbers"] / filled if filled else 0.0
    is_number = numeric_pct >= MOSTLY_NUMBERS

    all_different = filled > 1 and row["distinct_values"] > MOSTLY_DIFFERENT * filled
    long_whole = is_number and row["fractions"] == 0 and abs(row["median"]) >= LONG_NUMBER
    few = row["distinct_values"] <= MAX_CATEGORIES and row["distinct_values"] * 2 <= filled
    if column in private:
        reason = "private"
    elif filled == 0:
        reason = "all blank"
    elif kind.startswith(DATE_TYPES):
        reason = "dates"                  # shown as first and last date instead
    elif long_whole:
        reason = "identifier"
    elif is_number and row["fractions"] > 0:
        reason = ""                       # a measurement, even when no two values are the same
    elif all_different:
        reason = "nearly all different"
    elif is_number or few:
        reason = ""
    else:
        reason = "free text"

    result = {"column": column, "type": kind, "rows": int(row["rows"]), "blank": int(row["blank"]),
              "blank_pct": 100 * row["blank"] / row["rows"] if row["rows"] else 0.0,
              "distinct": int(row["distinct_values"]), "numeric_pct": numeric_pct}
    if is_number and not reason:
        # The rows at each end, and the next value in from it: a gap there points to a code.
        ends = con.execute(f"""
            WITH n AS (SELECT TRY_CAST(TRIM(CAST({quoted(column)} AS VARCHAR)) AS DOUBLE) AS num FROM {quoted(table)})
            SELECT COUNT(*) FILTER (WHERE num = $low), MIN(num) FILTER (WHERE num > $low),
                   COUNT(*) FILTER (WHERE num = $high), MAX(num) FILTER (WHERE num < $high)
            FROM n WHERE isfinite(num)
        """, {"low": float(row["min"]), "high": float(row["max"])}).fetchall()[0]
        result.update({"min": row["min"], "rows_at_min": ends[0], "next_min": ends[1], "median": row["median"],
                       "next_max": ends[3], "rows_at_max": ends[2], "max": row["max"]})
    if kind.startswith(DATE_TYPES) and column not in private and filled:
        first, last = con.execute(f"SELECT MIN({quoted(column)}), MAX({quoted(column)}) FROM {quoted(table)}").fetchall()[0]
        result.update({"first_date": str(first), "last_date": str(last)})
    result["values_not_shown"] = reason
    return result


def top_values(con, table, column):
    """The most common values of a column. Blanks are left out: the columns table counts those."""
    return con.execute(f"""
        WITH v AS (SELECT NULLIF(TRIM(CAST({quoted(column)} AS VARCHAR)), '') AS value FROM {quoted(table)})
        SELECT $name AS "column", value, COUNT(*) AS rows,
               100.0 * COUNT(*) / SUM(COUNT(*)) OVER () AS pct_of_filled
        FROM v WHERE value IS NOT NULL
        GROUP BY value QUALIFY COUNT(*) > 1 ORDER BY rows DESC, value LIMIT {TOP_VALUES}
    """, {"name": column}).df()


def profile_table(con, table, private=(), name=None, output_dir=OUTPUT_DIR):
    """Profile a DuckDB table, save the two tables and print them. Returns (columns, values)."""
    import pandas as pd

    described = con.execute(f"DESCRIBE {quoted(table)}").fetchall()
    kinds = {row[0]: row[1] for row in described}
    unknown = [c for c in private if c not in kinds]
    assert not unknown, f"private names columns that {table} does not have: {unknown}"

    columns = pd.DataFrame([profile_column(con, table, c, kind, set(private)) for c, kind in kinds.items()])
    # The reason column goes last, and min to last_date stay in the file even when no column has them.
    order = ["column", "type", "rows", "blank", "blank_pct", "distinct", "numeric_pct",
             "min", "rows_at_min", "next_min", "median", "next_max", "rows_at_max", "max", "first_date", "last_date", "values_not_shown"]
    columns = columns.reindex(columns=order)
    shown = columns.loc[columns["values_not_shown"] == "", "column"]
    parts = [top_values(con, table, c) for c in shown]
    values = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=["column", "value", "rows", "pct_of_filled"])

    # hash() turns each row into one number, so copies are counted without sorting whole rows.
    rows, different = con.execute(f"SELECT COUNT(*), COUNT(DISTINCT hash(t)) FROM {quoted(table)} AS t").fetchall()[0]

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = f"p1_profile_{name}_" if name else "p1_profile_"
    for label, frame in (("columns", columns), ("values", values)):
        frame.to_csv(output_dir / f"{stem}{label}.csv", index=False, float_format="%.12g")

    print(f"{table}: {rows:,} rows, {len(columns)} columns, {rows - different:,} rows that copy another row\n")
    print(columns.dropna(axis=1, how="all").round(2).to_string(index=False, na_rep=""))
    print(f"\nMost common values, with their share of the column (the file has up to {TOP_VALUES} for each)")
    if values.empty:
        print("  none shown")
    for column, group in values.groupby("column", sort=False):
        print(f"  {column}: " + ", ".join(f"{v} ({share:.1f}%)" for v, share in zip(group["value"][:5], group["pct_of_filled"])))
    print(f"\nsaved  {stem}columns.csv and {stem}values.csv; check them for personal data before committing")
    return columns, values


def main():
    p = argparse.ArgumentParser(description="Profile one table or file before cleaning.")
    p.add_argument("source", help="A .csv, .tsv, .txt or .parquet file, or a table name with --db")
    p.add_argument("--db", help="DuckDB database file that holds the table")
    p.add_argument("--name", help="Added to the output file names, when a project has more than one table")
    p.add_argument("--private", nargs="+", default=[], metavar="COLUMN", help="Columns that get counts only")
    args = p.parse_args()

    if args.db:
        # Checked first: DuckDB would create a missing file as an empty database.
        if not Path(args.db).is_file():
            sys.exit(f"Database not found: {args.db}")
        try:
            con = duckdb.connect(args.db, read_only=True)
        except duckdb.IOException as error:
            sys.exit(f"Could not open {args.db}. Either a notebook has it open (close it), or a newer DuckDB "
                     f"made it (use the project's .venv):\n{error}")
        table = args.source
        if not con.execute("SELECT COUNT(*) FROM information_schema.tables WHERE table_name = $t", {"t": table}).fetchall()[0][0]:
            sys.exit(f"{args.db} has no table called {table}")
    else:
        path = Path(args.source)
        if not path.is_file():
            sys.exit(f"File not found: {path} (for a table in a database, add --db)")
        con, table = duckdb.connect(), path.stem
        # Text files are read as text, so nothing is converted before it has been looked at.
        reader = "read_parquet($f)" if path.suffix.lower() == ".parquet" else "read_csv($f, all_varchar = true, header = true)"
        con.execute(f"CREATE TEMP TABLE {quoted(table)} AS SELECT * FROM {reader}", {"f": str(path)})
    profile_table(con, table, private=args.private, name=args.name)


if __name__ == "__main__":
    main()
