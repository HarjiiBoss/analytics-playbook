#!/usr/bin/env python3
"""
check_deck.py

Checks a presentation deck and the PDF exported from it, before the PDF is published (Playbook →
Presentation Standards). Run it from anywhere; it changes nothing:

    python3 ~/analytics-playbook/tools/check_deck.py deck.pptx slides.pdf
    python3 ~/analytics-playbook/tools/check_deck.py deck.pptx                 # before the export
    python3 ~/analytics-playbook/tools/check_deck.py deck.pptx slides.pdf --minutes 15

It stays in the playbook: the PowerPoint file, with its speaker notes, is private, and only the PDF
goes into a project. Needs pypdf for the PDF; the PowerPoint file is read with the standard library.

To fix (exit code 1):

  1. Words on a slide or in a chart that are not in the PDF: a label or a line cut off in the
     export, or a PDF older than the deck.
  2. A PDF with a different number of pages from the deck.
  3. Speaker notes in the PDF. They hold prepared answers and are private.
  4. A slide without speaker notes, or whose notes name no source. The title slide and the
     "Backup" divider need no source.

To review (exit code stays 0):

  5. Pictures. A chart is drawn as a native chart from the saved outputs, not pasted; a photo or
     a logo is fine.
  6. A talk more than a tenth longer than --minutes, estimated from the words in the notes of the main slides
     (those before a slide titled "Backup") at 130 words a minute. Text from "Sources:" onwards is
     not spoken and not counted.

It cannot judge the story: whether slide 2 gives the answer, whether each title states a finding,
and whether the figures are right are checked by reading (each figure against the outputs).
"""

import argparse
import logging
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
WORDS_A_MINUTE = 130
SOURCES = re.compile(r"\bSources?:")
STAGE_NOTE = re.compile(r"\[[^\]]*\]")          # "[1 minute]" is a cue, not something said
# A PDF may store these as different characters from the ones typed in PowerPoint.
SAME = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "−": "-",
                      "‑": "-", "\u00ad": None})


def squash(text):
    """Text without spaces or hyphens, so a line break inside a sentence or a word makes no difference."""
    return re.sub(r"[\s-]+", "", text.translate(SAME)).replace("ﬁ", "fi").replace("ﬂ", "fl")


def related(package, part, kind):
    """{relationship id: path} of the parts of one kind (slide, notesSlide, chart) a part points to."""
    rels = posixpath.join(posixpath.dirname(part), "_rels", posixpath.basename(part) + ".rels")
    if rels not in package.namelist():
        return {}
    found = {}
    for rel in ET.fromstring(package.read(rels)):
        if rel.get("Type", "").endswith("/" + kind):
            target = posixpath.join(posixpath.dirname(part), rel.get("Target"))
            found[rel.get("Id")] = posixpath.normpath(target).lstrip("/")
    return found


def paragraphs(element):
    """The text of each paragraph. Fields such as the slide number are left out."""
    lines = []
    for paragraph in element.iter(A + "p"):
        parts = [" " if node.tag == A + "br" else "".join(t.text or "" for t in node.iter(A + "t"))
                 for node in paragraph if node.tag in (A + "r", A + "br")]
        if "".join(parts).strip():
            lines.append("".join(parts).strip())
    return lines


def chart_text(chart):
    """Titles, category labels and (with a legend) series names: the chart's text a reader sees."""
    lines = paragraphs(chart)
    hidden = any(axis.find(C + "delete") is not None and axis.find(C + "delete").get("val") == "1"
                 for axis in chart.iter(C + "catAx"))
    series = list(chart.iter(C + "ser"))
    if series and not hidden:
        # Only text labels: a number or a date is stored unformatted, so it can differ on the slide.
        lines += [v.text for cat in series[0].findall(C + "cat") for ref in cat.iter(C + "strCache")
                  for v in ref.iter(C + "v") if v.text]
    if chart.find(f".//{C}legend") is not None:
        lines += [v.text for one in series for tx in one.findall(C + "tx") for v in tx.iter(C + "v") if v.text]
    return lines


def read_deck(path):
    """[{lines, notes, pictures}] for each slide, in the order they are shown."""
    slides = []
    with zipfile.ZipFile(path) as package:
        show = "ppt/presentation.xml"
        targets = related(package, show, "slide")
        for item in ET.fromstring(package.read(show)).iter(P + "sldId"):
            part = targets[item.get(R + "id")]
            slide = ET.fromstring(package.read(part))
            lines = paragraphs(slide)
            for chart in related(package, part, "chart").values():
                lines += chart_text(ET.fromstring(package.read(chart)))
            notes = ""
            for note in related(package, part, "notesSlide").values():
                for shape in ET.fromstring(package.read(note)).iter(P + "sp"):
                    kind = shape.find(f".//{P}ph")
                    if kind is not None and kind.get("type") == "body":
                        notes = "\n".join(paragraphs(shape))
            slides.append({"lines": lines, "notes": notes, "pictures": len(list(slide.iter(P + "pic")))})
    return slides


def read_pdf(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("pypdf is needed to read the PDF:  pip install pypdf")
    logging.getLogger("pypdf").setLevel(logging.ERROR)   # PowerPoint's PDFs draw harmless warnings
    return [squash(page.extract_text() or "") for page in PdfReader(path).pages]


def spoken_words(notes):
    return len(STAGE_NOTE.sub(" ", SOURCES.split(notes)[0]).split())


def is_divider(slide):
    return bool(slide["lines"]) and slide["lines"][0].lower().startswith("backup")


def check_slides(slides):
    problems, review = [], []
    for number, slide in enumerate(slides, 1):
        if not slide["notes"].strip():
            problems.append(f"slide {number}: no speaker notes")
        # The title slide and the divider before the backup slides hold no findings.
        elif number > 1 and not is_divider(slide) and not SOURCES.search(slide["notes"]):
            problems.append(f'slide {number}: the notes name no source (a line starting "Sources:")')
        if slide["pictures"]:
            review.append(f"slide {number}: {slide['pictures']} picture(s); a chart should be native, "
                          "drawn from the saved outputs")
    return problems, review


def check_pdf(slides, pages):
    if len(pages) != len(slides):
        return [f"the PDF has {len(pages)} pages and the deck {len(slides)} slides: export it again "
                "(slides only, one a page)"]
    problems = []
    everything = "".join(pages)
    for number, (slide, page) in enumerate(zip(slides, pages), 1):
        for line in slide["lines"]:
            lost = [word for word in line.split() if squash(word) not in page]
            if lost:
                problems.append(f"slide {number}: not in the PDF: {' '.join(lost[:6])}   (from \"{line[:70]}\")")
        # A note counts as leaked when a whole line of it, long enough not to be a slide title, is there.
        on_slides = squash(" ".join(slide["lines"]))
        for line in slide["notes"].split("\n"):
            if len(line.split()) >= 8 and squash(line) in everything and squash(line) not in on_slides:
                problems.append(f"slide {number}: speaker notes are in the PDF: \"{line[:60]}...\"")
                break
    return problems


def main():
    parser = argparse.ArgumentParser(description="Check a presentation deck and its exported PDF.")
    parser.add_argument("deck", type=Path, help="the PowerPoint file (.pptx)")
    parser.add_argument("pdf", type=Path, nargs="?", help="the PDF exported from it")
    parser.add_argument("--minutes", type=float, default=10, help="time available (default: %(default)s)")
    args = parser.parse_args()
    for path in (args.deck, args.pdf):
        if path and not path.is_file():
            sys.exit(f"Not found: {path}")

    slides = read_deck(args.deck)
    backup = next((i for i, slide in enumerate(slides) if is_divider(slide)), len(slides))
    problems, review = check_slides(slides)
    if args.pdf:
        problems += check_pdf(slides, read_pdf(args.pdf))

    minutes = sum(spoken_words(slide["notes"]) for slide in slides[:backup]) / WORDS_A_MINUTE
    if minutes > args.minutes * 1.1:        # the estimate is rough, so allow a tenth
        review.append(f"the notes take about {minutes:.1f} minutes to say, over the {args.minutes:g} available: "
                      "time it aloud, then cut")

    print(f"{args.deck.name}: {backup} main slides, {max(len(slides) - backup - 1, 0)} backup, "
          f"about {minutes:.1f} minutes of notes.")
    for title, items in (("To fix", problems), ("To review", review)):
        if items:
            print(f"\n{title} ({len(items)}):")
            for item in items:
                print("  " + item)
    if not problems:
        print("\nNothing to fix." + ("" if args.pdf else " The PDF was not checked: name it after the deck."))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
