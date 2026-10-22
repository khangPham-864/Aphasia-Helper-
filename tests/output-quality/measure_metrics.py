#!/usr/bin/env python3
"""
measure_metrics.py
Measure every original and simplified page and write ethan-test-result/metrics.csv.

Run this from inside the output-quality folder:

    python3 measure_metrics.py

For each HTML file it records:
    words, fkgl        reading grade (Flesch-Kincaid, textstat 0.7.3)
    asl                average words per sentence
    headings ... divs  counts of page elements, used to compare layout and
                       to see what was removed (links, images, lists)

It uses no API and changes no other file. Pages with fewer than 20 words
get no reading grade, because the formula is not meaningful for them.
"""

import csv
import re
import sys
from pathlib import Path

try:
    import textstat
    from bs4 import BeautifulSoup
except ImportError:
    sys.exit("Missing packages. Run:  pip install -r requirements.txt")

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ethan-test-result" / "metrics.csv"

SETS = {
    "original": "originals",
    "v1": "ethan-test-result/pilot/Prompt1",
    "michael": "ethan-test-result/pilot/Prompt2",
    "v2": "ethan-test-result/main-round",
}


def visible_text(soup):
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    return re.sub(r"\s+", " ", soup.get_text(separator=" ")).strip()


def structure(soup):
    return {
        "headings": len(soup.find_all(re.compile(r"^h[1-6]$"))),
        "paragraphs": len(soup.find_all("p")),
        "list_items": len(soup.find_all("li")),
        "links": len(soup.find_all("a")),
        "images": len(soup.find_all("img")),
        "tables": len(soup.find_all("table")),
        "divs": len(soup.find_all("div")),
    }


def main():
    rows = []
    for label, rel in SETS.items():
        base = ROOT / rel
        if not base.exists():
            continue
        for f in sorted(base.rglob("*.html")):
            parts = f.relative_to(base).parts
            page = parts[0] if len(parts) > 1 else f.stem
            m = re.search(r"L([123])", f.stem, re.I)
            level = f"L{m.group(1)}" if m else "-"
            run = "run1" if "run1" in f.stem.lower() else "run0"

            soup = BeautifulSoup(f.read_text(encoding="utf-8", errors="replace"), "html.parser")
            text = visible_text(soup)
            words = len(text.split())
            if words < 20:
                fkgl = asl = None
            else:
                fkgl = round(textstat.flesch_kincaid_grade(text), 2)
                asl = round(words / max(textstat.sentence_count(text), 1), 2)

            rows.append({
                "set": label, "page": page, "level": level, "run": run,
                "file": str(f.relative_to(ROOT)),
                "bytes": f.stat().st_size,
                "words": words, "fkgl": fkgl, "asl": asl,
                **structure(soup),
            })

    with OUT.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"{len(rows)} files measured -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
