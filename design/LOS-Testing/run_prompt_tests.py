"""
Run the prompt tests without the browser extension.

Three prompt sets, four test pages, three levels:

    --set ethan-before   Ethan's prompts before the expert feedback  -> pilot/Prompt1
    --set michael        Michael's prompts                            -> pilot/Prompt2
    --set ethan-after    Ethan's prompts after the expert feedback   -> main-round
    --set all            all three (default)

For each run the script sends the original page HTML plus one level's rules to
Gemini, in the same way as the extension's backend, and saves:

    {page}/html/L{level}-run{n}.html         simplified HTML
    {page}/screenshot/L{level}-run{n}.png    full-page screenshot, 1440px wide

Run from the project root:

    .venv/bin/python design/LOS-Testing/run_prompt_tests.py --model gemini-3.6-flash

Runs that already have an HTML file are skipped, so if the script stops
(daily limit, error), run the same command again later and it carries on.
"""

import argparse
import csv
import importlib.util
import re
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path("design/LOS-Testing")
ORIGINALS = ROOT / "originals"
RESULTS = ROOT / "ethan-test-result"

PAGES = ["metrosouth", "riverfire", "linux-man", "servicesaustralia"]
LEVELS = [1, 2, 3]

# prompt file and output folder for each set
SETS = {
    "ethan-before": {
        "prompts": [RESULTS / "pilot" / "Prompt1" / "prompts_Ethan.py"],
        "out": RESULTS / "pilot" / "Prompt1",
        "repeat": False,
    },
    "michael": {
        "prompts": [ROOT / "prompts-michael.md"],
        "out": RESULTS / "pilot" / "Prompt2",
        "repeat": False,
    },
    "ethan-after": {
        "prompts": [ROOT / "prompts_Ethan_v2.py", ROOT / "prompts 2_Ethan.py",
                    RESULTS / "main-round" / "prompts 2_Ethan.py"],
        "out": RESULTS / "main-round",
        "repeat": True,   # Metro South run 3 times per level
    },
}
REPEAT_PAGE = "metrosouth"
WAIT_SECONDS = 65   # pause between requests (free-tier per-minute limit)

# same template as src/backend/prompts.py
TEMPLATE = (
    "Given the attached HTML, convert it to an aphasia-friendly form using these rules. "
    "Your response should be only HTML, with no commentary or preamble. "
    "{rules}.\n\n{content}"
)


def first_existing(paths):
    for p in paths:
        if p.exists():
            return p
    sys.exit("Prompt file not found. Looked for:\n  " + "\n  ".join(str(p) for p in paths))


def load_py_rules(path: Path):
    spec = importlib.util.spec_from_file_location("prompt_set", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.RULES_BY_LEVEL


def load_michael_rules(path: Path):
    # prompts-michael.md has sections "## Simple", "## Standard", "## Complex"
    text = path.read_text(encoding="utf-8")
    sections = {}
    for name, body in re.findall(r"^##\s*(\w+)\s*\n(.*?)(?=^##\s|\Z)", text, re.M | re.S):
        lines = [line.strip() for line in body.strip().splitlines() if line.strip()]
        sections[name.lower()] = "\n".join(lines)
    missing = [n for n in ("simple", "standard", "complex") if n not in sections]
    if missing:
        sys.exit(f"Missing sections in {path}: {missing}")
    return {1: sections["simple"], 2: sections["standard"], 3: sections["complex"]}


def load_rules(set_name):
    path = first_existing(SETS[set_name]["prompts"])
    rules = load_michael_rules(path) if path.suffix == ".md" else load_py_rules(path)
    return rules, path


def read_api_key() -> str:
    for line in Path(".env").read_text().splitlines():
        if line.startswith("GEMINI_API_KEY"):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("GEMINI_API_KEY not found in .env")


def find_original(page: str) -> Path:
    folder = ORIGINALS / page
    preferred = folder / "original.html"
    if preferred.exists():
        return preferred
    found = sorted(folder.glob("*.html"))
    if not found:
        sys.exit(f"No original HTML found in {folder}")
    return found[0]


def strip_code_fence(text: str) -> str:
    # same clean-up as src/backend/llm/gemini.py
    match = re.match(r"^```(?:html)?\s*\n(.*)\n```$", text.strip(), re.DOTALL)
    return match.group(1).strip() if match else text.strip()


def paths_for(set_name, page, level, run):
    folder = SETS[set_name]["out"] / page
    name = f"L{level}-run{run}"
    return folder / "html" / f"{name}.html", folder / "screenshot" / f"{name}.png"


def plan_runs(set_names):
    # one run of everything first, page by page, so the three sets stay comparable
    runs = [(s, page, level, 1) for page in PAGES for level in LEVELS for s in set_names]
    for s in set_names:
        if SETS[s]["repeat"]:
            runs += [(s, REPEAT_PAGE, level, n) for n in (2, 3) for level in LEVELS]
    return runs


def take_screenshot(html_path: Path, png_path: Path):
    from playwright.sync_api import sync_playwright
    png_path.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(1500)
        page.screenshot(path=str(png_path), full_page=True)
        browser.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--set", default="all", choices=["all", *SETS])
    parser.add_argument("--model", default="gemini-3.6-flash")
    parser.add_argument("--no-screenshot", action="store_true",
                        help="only save HTML")
    parser.add_argument("--screenshots-only", action="store_true",
                        help="no API calls; make missing screenshots from existing HTML")
    parser.add_argument("--check", action="store_true",
                        help="no API calls; show what would run and check all files are found")
    args = parser.parse_args()

    set_names = list(SETS) if args.set == "all" else [args.set]
    runs = plan_runs(set_names)
    todo = [r for r in runs if not paths_for(*r)[0].exists()]

    if args.check:
        for s in set_names:
            rules, path = load_rules(s)
            print(f"{s:13s} prompts: {path}  (levels {sorted(rules)}; "
                  f"level 1 starts: {rules[1][:45]!r})")
        for page in PAGES:
            print(f"original     {page:18s} {find_original(page)}")
        print(f"\nRuns planned: {len(runs)}   still to do: {len(todo)}")
        for r in todo[:5]:
            print("  next:", paths_for(*r)[0])
        return

    if args.screenshots_only:
        for r in runs:
            html_path, png_path = paths_for(*r)
            if html_path.exists() and not png_path.exists():
                take_screenshot(html_path, png_path)
                print(f"screenshot  {png_path}")
        return

    from google import genai
    from google.genai import types

    rules = {s: load_rules(s)[0] for s in set_names}
    client = genai.Client(
        api_key=read_api_key(),
        http_options=types.HttpOptions(
            timeout=240000,
            # one attempt only: automatic retries use up the daily request limit
            retry_options=types.HttpRetryOptions(attempts=1),
        ),
    )

    log_path = RESULTS / "run_log.csv"
    new_log = not log_path.exists()
    log = open(log_path, "a", newline="")
    writer = csv.writer(log)
    if new_log:
        writer.writerow(["timestamp", "set", "page", "level", "run", "model", "status", "seconds", "note"])

    print(f"Model: {args.model}   Runs left: {len(todo)} of {len(runs)}")

    for i, (s, page, level, run) in enumerate(todo):
        html_path, png_path = paths_for(s, page, level, run)
        html_path.parent.mkdir(parents=True, exist_ok=True)

        original = find_original(page).read_text(encoding="utf-8", errors="ignore")
        prompt = TEMPLATE.format(rules=rules[s][level], content=original)

        print(f"[{i + 1}/{len(todo)}] {s} {page} L{level} run{run} ...", end=" ", flush=True)
        start = time.time()
        try:
            response = client.models.generate_content(model=args.model, contents=prompt)
            html = strip_code_fence(response.text or "")
            if not html:
                raise RuntimeError("empty response")
            html_path.write_text(html, encoding="utf-8")
            seconds = round(time.time() - start)
            writer.writerow([datetime.now().isoformat(timespec="seconds"), s, page, level, run,
                             args.model, "ok", seconds, ""])
            log.flush()
            print(f"saved ({seconds}s)")
            if not args.no_screenshot:
                take_screenshot(html_path, png_path)
        except Exception as e:
            seconds = round(time.time() - start)
            message = str(e)
            writer.writerow([datetime.now().isoformat(timespec="seconds"), s, page, level, run,
                             args.model, "error", seconds, message[:200]])
            log.flush()
            print(f"FAILED: {message[:150]}")
            if "429" in message and "PerDay" in message:
                print("\nDaily request limit reached for this model. "
                      "Run the same command again tomorrow; finished runs are kept.")
                break

        if i < len(todo) - 1:
            time.sleep(WAIT_SECONDS)

    log.close()
    done = sum(paths_for(*r)[0].exists() for r in runs)
    print(f"\nFinished runs: {done} of {len(runs)}. Log: {log_path}")


if __name__ == "__main__":
    main()
