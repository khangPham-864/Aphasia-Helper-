#!/usr/bin/env python3
"""
accessibility_audit.py
Run axe-core over the LOS-Testing outputs and record every WCAG violation.

Run this from inside the LOS-Testing folder.

    python3 accessibility_audit.py check     verify the dependencies
    python3 accessibility_audit.py run       audit everything
    python3 accessibility_audit.py run --only originals
    python3 accessibility_audit.py summary   re-print the summary

Dependencies:
    pip install playwright axe-playwright-python
    playwright install chromium
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
OUT_DIR = ROOT / "accessibility"

# Where to look for HTML. Label -> glob patterns, tried in order.
SOURCES = {
    "original": [
        "originals/*/*.html",
        "originals/*/html/*.html",
    ],
    "prompt1": [
        "ethan-test-result/pilot/Prompt1/*/html/*.html",
        "ethan-test-result/pilot/Prompt1/*/*.html",
    ],
    "prompt2": [
        "ethan-test-result/pilot/Prompt2/*/html/*.html",
        "ethan-test-result/pilot/Prompt2/*/*.html",
    ],
    "v2": [
        "ethan-test-result/main-round/*/html/*.html",
        "ethan-test-result/main-round/*/*.html",
    ],
}

LEVEL_PATTERNS = [
    (re.compile(r"(?:^|[^a-z])l1(?:[^0-9]|$)", re.I), "L1"),
    (re.compile(r"(?:^|[^a-z])l2(?:[^0-9]|$)", re.I), "L2"),
    (re.compile(r"(?:^|[^a-z])l3(?:[^0-9]|$)", re.I), "L3"),
    (re.compile(r"level[-_ ]?1", re.I), "L1"),
    (re.compile(r"level[-_ ]?2", re.I), "L2"),
    (re.compile(r"level[-_ ]?3", re.I), "L3"),
    (re.compile(r"simple", re.I), "L1"),
    (re.compile(r"standard", re.I), "L2"),
    (re.compile(r"complex", re.I), "L3"),
]

# axe rules that only make sense on a complete document. If the file we
# audited was a body fragment, these are an artefact of how the page was
# saved, not a real defect — so they are flagged rather than counted.
DOCUMENT_LEVEL_RULES = {
    "html-has-lang",
    "html-lang-valid",
    "html-xml-lang-mismatch",
    "document-title",
    "landmark-one-main",
    "page-has-heading-one",
    "region",
    "bypass",
}


def detect_level(path: Path) -> str:
    text = f"{path.parent.name}/{path.stem}"
    for pattern, label in LEVEL_PATTERNS:
        if pattern.search(text):
            return label
    return "-"


def detect_page(path: Path, label: str) -> str:
    """The page name is the folder above html/, or the folder itself."""
    parts = [p for p in path.parts]
    if "html" in parts:
        i = parts.index("html")
        if i > 0:
            return parts[i - 1]
    return path.parent.name


def discover():
    """Return [(label, page, level, path), ...] with no duplicates."""
    found = []
    seen = set()
    for label, patterns in SOURCES.items():
        for pattern in patterns:
            for path in sorted(ROOT.glob(pattern)):
                if path in seen or not path.is_file():
                    continue
                seen.add(path)
                found.append((label, detect_page(path, label), detect_level(path), path))
    return found


def is_fragment(html: str) -> bool:
    head = html[:2000].lower()
    return "<html" not in head and "<!doctype" not in head


def wrap_fragment(html: str) -> str:
    return (
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
        "<title>fragment</title></head><body>" + html + "</body></html>"
    )


def check():
    ok = True
    try:
        import playwright  # noqa: F401
        print("  playwright           installed")
    except ImportError:
        print("  playwright           MISSING   pip install playwright")
        ok = False
    try:
        from axe_playwright_python.sync_playwright import Axe  # noqa: F401
        print("  axe-playwright       installed")
    except ImportError:
        print("  axe-playwright       MISSING   pip install axe-playwright-python")
        ok = False

    if ok:
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                browser = p.chromium.launch()
                browser.close()
            print("  chromium             launches")
        except Exception as exc:
            print(f"  chromium             FAILED    {exc}")
            print("                       playwright install chromium")
            ok = False

    files = discover()
    print(f"\n  {len(files)} HTML files found")
    by_label = {}
    for label, page, level, _ in files:
        by_label.setdefault(label, []).append((page, level))
    for label in SOURCES:
        rows = by_label.get(label, [])
        print(f"    {label:<10} {len(rows):>3}")
        if not rows:
            print(f"               (no match — check the paths in SOURCES)")

    return ok


def run(only=None, limit=None):
    from playwright.sync_api import sync_playwright
    from axe_playwright_python.sync_playwright import Axe

    files = discover()
    if only:
        files = [f for f in files if f[0] == only]
    if limit:
        files = files[:limit]

    if not files:
        print("Nothing to audit. Run 'check' to see what was found.")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = OUT_DIR / "_render"
    tmp.mkdir(exist_ok=True)

    rows = []
    axe = Axe()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page_ctx = browser.new_page(viewport={"width": 1280, "height": 900})

        for n, (label, page_name, level, path) in enumerate(files, 1):
            rel = path.relative_to(ROOT)
            print(f"[{n}/{len(files)}] {label:<9} {page_name:<18} {level:<3} {rel}")

            raw = path.read_text(encoding="utf-8", errors="replace")
            fragment = is_fragment(raw)
            if fragment:
                target = tmp / f"{label}_{page_name}_{level}_{path.stem}.html"
                target.write_text(wrap_fragment(raw), encoding="utf-8")
                url = target.as_uri()
            else:
                url = path.as_uri()

            try:
                page_ctx.goto(url, wait_until="load", timeout=30000)
                page_ctx.wait_for_timeout(400)
                result = axe.run(page_ctx)
            except Exception as exc:
                print(f"           ERROR {exc}")
                rows.append({
                    "set": label, "page": page_name, "level": level,
                    "file": str(rel), "fragment": fragment,
                    "rule": "_audit_error", "impact": "", "wcag": "",
                    "nodes": 0, "document_level": False,
                    "description": str(exc)[:200], "help_url": "",
                })
                continue

            data = result.response
            violations = data.get("violations", [])
            if not violations:
                print("           clean")
            for v in violations:
                wcag = ",".join(t for t in v.get("tags", []) if t.startswith("wcag"))
                doc_level = v["id"] in DOCUMENT_LEVEL_RULES
                rows.append({
                    "set": label,
                    "page": page_name,
                    "level": level,
                    "file": str(rel),
                    "fragment": fragment,
                    "rule": v["id"],
                    "impact": v.get("impact") or "",
                    "wcag": wcag,
                    "nodes": len(v.get("nodes", [])),
                    "document_level": doc_level and fragment,
                    "description": v.get("help", ""),
                    "help_url": v.get("helpUrl", ""),
                })
            if violations:
                worst = sorted(
                    violations,
                    key=lambda v: ["critical", "serious", "moderate", "minor"].index(
                        v.get("impact") or "minor"
                    ),
                )[0]
                print(f"           {len(violations)} violations, worst: "
                      f"{worst.get('impact')} / {worst['id']}")

            (OUT_DIR / "raw").mkdir(exist_ok=True)
            raw_name = f"{label}__{page_name}__{level}__{path.stem}.json"
            (OUT_DIR / "raw" / raw_name).write_text(
                json.dumps(data, indent=2), encoding="utf-8"
            )

        browser.close()

    csv_path = OUT_DIR / "axe-results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nWrote {csv_path}  ({len(rows)} rows)")

    summary()


def summary():
    csv_path = OUT_DIR / "axe-results.csv"
    if not csv_path.exists():
        print("No results yet. Run 'run' first.")
        return

    with csv_path.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    real = [r for r in rows if r["document_level"] != "True" and r["rule"] != "_audit_error"]

    print("\nViolations by set and impact")
    print("-" * 56)
    impacts = ["critical", "serious", "moderate", "minor"]
    sets = []
    for r in real:
        if r["set"] not in sets:
            sets.append(r["set"])
    print(f"{'set':<12}" + "".join(f"{i:>11}" for i in impacts))
    for s in sets:
        counts = [sum(1 for r in real if r["set"] == s and r["impact"] == i) for i in impacts]
        print(f"{s:<12}" + "".join(f"{c:>11}" for c in counts))

    print("\nMost common rules")
    print("-" * 56)
    tally = {}
    for r in real:
        tally.setdefault(r["rule"], {"impact": r["impact"], "sets": {}})
        tally[r["rule"]]["sets"][r["set"]] = tally[r["rule"]]["sets"].get(r["set"], 0) + 1
    ordered = sorted(tally.items(), key=lambda kv: -sum(kv[1]["sets"].values()))
    for rule, info in ordered[:15]:
        where = " ".join(f"{s}:{c}" for s, c in info["sets"].items())
        print(f"  {rule:<34} {info['impact']:<9} {where}")

    print("\nIntroduced vs inherited")
    print("-" * 56)
    orig_rules = {r["rule"] for r in real if r["set"] == "original"}
    for s in sets:
        if s == "original":
            continue
        ours = {r["rule"] for r in real if r["set"] == s}
        introduced = sorted(ours - orig_rules)
        fixed = sorted(orig_rules - ours)
        print(f"  {s}")
        print(f"    introduced by us : {', '.join(introduced) or 'none'}")
        print(f"    no longer present: {', '.join(fixed) or 'none'}")

    skipped = sum(1 for r in rows if r["document_level"] == "True")
    if skipped:
        print(f"\n{skipped} document-level findings excluded (file was a body "
              f"fragment, so the missing wrapper is a saving artefact).")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["check", "run", "summary"])
    ap.add_argument("--only", help="audit one set only: original, prompt1, prompt2, v2")
    ap.add_argument("--limit", type=int, help="stop after N files (for a trial run)")
    args = ap.parse_args()

    if args.command == "check":
        sys.exit(0 if check() else 1)
    elif args.command == "run":
        run(only=args.only, limit=args.limit)
    else:
        summary()
