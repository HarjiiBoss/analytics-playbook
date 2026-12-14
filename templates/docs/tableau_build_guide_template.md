# Tableau Build Guide: [Dashboard name]

<!-- Template for the step-by-step guide used to build a project's dashboard. Write the guide for each project from this file, as a Word document kept with the project's working files, not in the repository: it is instructions for the builder, and the published record is docs/tableau_blueprint.md, docs/house_style.md and the .twbx. Number every step, so a step can be referred to while building. Keep Parts A, F and G and the recipes as they are; fill in Parts B to E for the project. -->

[Project title]. [Author], [date]. Builds the dashboard planned in `docs/tableau_blueprint.md`, to match the approved mockup. Colours and fonts are the house style in `docs/house_style.md`.

---

# Part A. Rules for Every Step

1. **No typed figures.** Every number on the dashboard (KPI values, sheet titles, key lines, panel text) comes from a field or a calculated field. Typed text holds words only (Chart Integrity).
2. **Aggregated tables only.** The workbook connects to result tables in `outputs/`, never customer-level or event-level data: anyone can download a Tableau Public workbook.
3. **Sheet names:** `NN - Type - Name`, numbered KPIs first, then charts, then tables, then text sheets, so every chart is numbered before any table (`01 - KPI - …`, `05 - Chart - …`, `07 - Table - …`, `08a - Text - …`).
4. **Gold marks one thing per sheet:** the finding its title states (`docs/house_style.md` → Colour Palette). A highlight table marks its finding as the house style says.
5. **Fonts:** Tableau Bold and Tableau Light only, at the sizes in the house style's Typography table.
6. **Layout:** tiled containers, every one renamed; floating only for a true overlay (Part E).

---

# Part B. Data Sources

| Data source | File | Rows | Used by |
|-------------|------|-----:|---------|
| | `outputs/…csv` | | |

1. Connect → To a File → Text file, and open the first file. Rename the data source (double-click its name) as in the table.
2. Add each other file as its own data source (Data → New Data Source) and rename it.
3. Set each column's type where Tableau guesses wrong (dates as Date, flags as Boolean).

---

# Part C. Calculated Fields

| Data source | Field | Formula | Used by |
|-------------|-------|---------|---------|
| | | | |

---

# Part D. Worksheets

<!-- One numbered sub-part per sheet, in sheet-number order: source, shelves, mark type, colours, labels, axis, title (with the fields inserted), tooltip. -->

On every sheet: Format → Lines → grid lines, zero lines and dividers off (except where stated); Format → Borders → none; background white; sheet title hidden on the sheet and shown on the dashboard only where Part E says.

---

# Part E. Dashboard

1. New Dashboard, named `DB01 - [Name]`. Size: Fixed, 1366 × 768. Background white. Outer padding 8.
2. Drag a **Vertical** container onto the canvas (tiled, not floating). Rename it `VC - Main` (Layout pane → Item hierarchy → right-click → Rename Dashboard Item).
3. Inside it, add one **Horizontal** container per row, renamed and given a fixed height (container drop-down → Edit Height…). Project 10's `ga4_funnel_dashboard` is the reference:

```text
DB01 - [Name]                          Fixed 1366 x 768, outer padding 8
└── VC - Main                          vertical
    ├── HC - Title Row                 height 64:  title text | filters or parameter control, if any (inside the band)
    ├── HC - KPI Row                   height 104: 01 | 02 | 03 | 04  (Distribute Contents Evenly)
    ├── HC - Chart Row                 height 276: main chart (fixed width) | supporting chart
    ├── HC - Bottom Row                height 244: table or third chart (fixed width) | Insight panel | Recommendation panel
    └── Footer text                    height 16, background #DAE3F3 (footer_band), text right-aligned
```

4. Drop each sheet into its row. Give the first sheet in a row a fixed width (drop-down → Edit Width…); the last object takes the rest.
5. KPI row: container drop-down → Distribute Contents Evenly. Each KPI sheet: navy background, inner padding 8, outer padding 4.
6. Chart cards: each chart and table sheet on the dashboard gets Layout → Background `#F5F5F5` (`card`), outer padding 4, inner padding 4, border none. Its title shows inside the card, top left. Marks that are not the finding are navy on a card (`docs/house_style.md` → Colour Palette, rule 5).
7. Caveat notes: a text line inside the chart's sheet (an annotation or the sheet's caption area), Tableau Light italic 8 pt, its figures from fields.
8. Panels are the object itself: a text object, or a vertical container `VC - Insight Panel` holding the heading text and the text sheets, with navy background and inner padding 12. No blank objects behind them.
9. Show the sheet title on the dashboard for charts and tables only; KPI and text sheets show none.
10. Floating objects are for true overlays only. Each floating object is recorded under Layout Notes in `docs/tableau_blueprint.md` with the reason.

| Container or object | Fixed height | Fixed width | Inner padding | Background |
|---------------------|-------------:|------------:|--------------:|------------|
| | | | | |

---

# Part F. Tooltips

1. Worksheet → Tooltip on every chart and table: Show tooltips on, Responsive; Include command buttons off; Allow selection by category off.
2. First line: the mark's name, Tableau Bold 9 pt navy. Lines below: each label in Tableau Light 9 pt text colour, its value in Tableau Bold 9 pt navy.
3. Every field in a tooltip is on that sheet's Marks card.
4. KPI and text sheets: tooltips off (Marks card → Tooltip → untick Show tooltips).

---

# Part G. Check, Save and Publish

1. Compare every figure on the dashboard with the output it comes from: [list each figure and its file].
2. Hover every chart and table: tooltips show the right values and formats, and clicking a mark offers no Keep Only or Exclude.
3. Save as a packaged workbook to `tableau/[name].twbx`.
4. Publish to Tableau Public, then check the dashboard **on Tableau Public**, not only in Desktop: Public draws fonts slightly larger, so a text box that fits in Desktop can show `#####` or cut a line online. Fix it in the workbook and publish again.
5. Export the dashboard image to `assets/dashboard_preview.png`.
6. Add a row for each worksheet to `docs/charts.md` (`tableau/[name].twbx > [sheet name]`).

---

# Tableau Recipes

Each one was found while building a portfolio dashboard and checked in the Tableau interface.

| Task | How | Why |
|------|-----|-----|
| Create a calculated field | Type the field's name in the box at the top before the formula | A calculation with an empty name shows "The calculation contains errors" even when the formula is right |
| A FIXED LOD field on a view | Use it as MIN (or ATTR), never SUM | A FIXED value repeats on every row, so SUM multiplies it by the row count |
| Format one bar's label differently (the gold bar in bold navy) | Two label fields: `IF [is finding] THEN [value] END` and `IF NOT [is finding] THEN [value] END`, both on Label, side by side with no space, each formatted separately | Tableau has no per-mark label format; each bar shows the one field that is not empty on it |
| Labels on a highlight table | Set only the font and size of each line, never the colour | A colour set in Edit Label overrides the automatic contrast colour, so text stays dark on the darkest cells. If a colour was set, Reset and retype |
| A figure in a sheet title or tooltip | Set the number format on the field itself (Data pane → right-click → Default Properties → Number Format) | A format set on the Marks card does not reach a title |
| Tooltip on a dual-axis sheet | Show the value from a separate field (a calculated copy of the measure, with its own default format) | The axis field carries the axis format (for example millions), which the tooltip would repeat |
| Edit Sizes on a mark | Put a numeric field on Size (`IF [is finding] THEN 2 ELSE 1 END`), not a true/false field | A Boolean on Size has no Edit Sizes |
| Synchronize Axis | Show the right axis header first (right-click the second pill → Show Header), synchronise, then hide it | Synchronize Axis is only offered on a visible axis |
| An axis in millions | Format → Axis → Numbers → Currency (Custom), Display units Millions, 1 decimal | With 0 decimals, nearby ticks round to the same label |
| Text sheets (KPI cards, panel bullets) | Tooltips off | A tooltip on a text sheet repeats the text it is hovering over |
