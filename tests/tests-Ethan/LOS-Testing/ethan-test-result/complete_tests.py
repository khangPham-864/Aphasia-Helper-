#!/usr/bin/env python3
"""
Complete the LOS test matrix.

Fills in the missing simplified HTML and screenshots across all three prompt
sets, without touching the existing folder structure or any file already
generated.

Place this file in the SAME folder as run_log.csv, i.e.:

    ethan-test-result/
    ├── complete_tests.py        <- here
    ├── run_log.csv
    ├── pilot/Prompt1/           (prompts_Ethan.py)
    ├── pilot/Prompt2/           (prompts-michael.md)
    └── main-round/              (prompts_Ethan_v2.py)

Commands:
    python3 complete_tests.py status     show what is done and what is missing
    python3 complete_tests.py run        do everything, unattended
    python3 complete_tests.py fetch      download and cache the source pages
    python3 complete_tests.py generate   generate missing HTML only
    python3 complete_tests.py shots      render missing PNG only

To leave it running while you do other work:

    nohup python3 complete_tests.py run > progress.log 2>&1 &
    tail -f progress.log          # watch it; Ctrl+C stops watching, not the job

Three things make it safe to leave alone:

1. Every output is written to disk the moment it arrives, and the script skips
   anything that already exists. An interruption costs at most one output.
2. A failure never stops the batch. Failures are logged and retried on a later
   pass, up to --passes times.
3. Pauses between calls are sized from the page's own token count, so large
   pages do not trip the per-minute quota.

Dependencies:
    pip install requests beautifulsoup4 google-genai python-dotenv
    pip install playwright && playwright install chromium     (for screenshots)
"""

import argparse
import csv
import importlib.util
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

import requests
from bs4 import BeautifulSoup, Comment
from dotenv import load_dotenv


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent
SOURCE_CACHE = ROOT / "_source"
RUN_LOG = ROOT / "run_log.csv"

SETS = {
    "pilot/Prompt1": {"file": "prompts_Ethan.py", "kind": "py", "log_name": "ethan-before"},
    "pilot/Prompt2": {"file": "prompts-michael.md", "kind": "md", "log_name": "michael"},
    "main-round": {"file": "prompts_Ethan_v2.py", "kind": "py", "log_name": "ethan-after"},
}

PAGES = {
    "metrosouth": "https://www.metrosouth.health.qld.gov.au/patients-and-visitors/going-to-hospital/specialist-outpatient-appointments",
    "riverfire": "https://www.brisbanefestival.com.au/events/riverfire-2026",
    "linux-man": "https://man7.org/linux/man-pages/man3/printf.3.html",
    "servicesaustralia": "https://www.servicesaustralia.gov.au/school-years?context=60007",
}

LEVELS = [1, 2, 3]
RUN_NUMBER = 1

DEFAULT_MODEL = "gemini-3.6-flash"
DEFAULT_PASSES = 3

# Free tier allows this many input tokens per model per minute. Pauses are
# sized from it so a large page does not exhaust the window.
TOKENS_PER_MINUTE = 250_000
MIN_PAUSE = 15
MAX_PAUSE = 90

RETRY_DELAYS = [15, 30, 60, 120]
MIN_SOURCE_TEXT_CHARS = 500

SHOT_WIDTH = 1280
SHOT_SCALE = 1

PROMPT_TEMPLATE = (
    "Given the attached HTML, convert it to an aphasia-friendly form using these rules. "
    "Your response should be only HTML, with no commentary or preamble. "
    "{rules}.\n\n{content}"
)


def say(*args):
    """Print and flush, so output appears live when redirected to a log file."""
    print(*args, flush=True)


# ---------------------------------------------------------------------------
# API key
# ---------------------------------------------------------------------------

def find_api_key():
    """Look for GEMINI_API_KEY in the environment, then in any .env above us.

    The repo keeps .env at its root, which can be several folders above this
    script, so walk up the tree rather than guessing a fixed depth.
    """
    if os.getenv("GEMINI_API_KEY"):
        return os.getenv("GEMINI_API_KEY"), "environment"

    for folder in [ROOT, *ROOT.parents]:
        candidate = folder / ".env"
        if candidate.exists():
            load_dotenv(candidate, override=False)
            if os.getenv("GEMINI_API_KEY"):
                return os.getenv("GEMINI_API_KEY"), str(candidate)

    return None, None


# ---------------------------------------------------------------------------
# Loading prompts
# ---------------------------------------------------------------------------

def load_py_prompts(path):
    """Import a prompts_*.py file and return its RULES_BY_LEVEL dict.

    Loaded by file path under a unique module name so the two Python prompt
    files can coexist without one shadowing the other.
    """
    spec = importlib.util.spec_from_file_location(f"_prompts_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    if not hasattr(module, "RULES_BY_LEVEL"):
        raise AttributeError(f"{path.name} has no RULES_BY_LEVEL")

    return {int(k): v for k, v in module.RULES_BY_LEVEL.items()}


def load_md_prompts(path):
    """Parse a markdown prompt file with '## Simple / Standard / Complex'.

    Michael's prompts are markdown rather than Python, so the headings map onto
    the level numbers used everywhere else: Simple 1, Standard 2, Complex 3.
    """
    heading_to_level = {"simple": 1, "standard": 2, "complex": 3}
    rules, current, buffer = {}, None, []

    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^##\s+(\w+)", line.strip())
        if match:
            if current is not None:
                rules[current] = "\n".join(buffer).strip()
            current = heading_to_level.get(match.group(1).lower())
            buffer = []
            continue
        if current is not None:
            buffer.append(line)

    if current is not None:
        rules[current] = "\n".join(buffer).strip()

    missing = [lvl for lvl in LEVELS if not rules.get(lvl)]
    if missing:
        raise ValueError(f"{path.name} is missing levels: {missing}")

    return rules


def load_prompts(set_name):
    config = SETS[set_name]
    path = ROOT / set_name / config["file"]
    if not path.exists():
        raise FileNotFoundError(f"prompt file not found: {path}")
    return load_py_prompts(path) if config["kind"] == "py" else load_md_prompts(path)


# ---------------------------------------------------------------------------
# File placement — follows the layout that already exists
# ---------------------------------------------------------------------------

def detect_naming(set_name, page):
    """Return the filename suffix this folder already uses: '-run1' or ''.

    The existing results use two conventions, L1.html in some folders and
    L1-run1.html in others. New files follow whatever the target folder already
    does; if it is empty, whatever the rest of that set does; failing both,
    -run1.
    """
    def tally(folder):
        if not folder.is_dir():
            return 0, 0
        return (len(list(folder.glob("L[0-9]-run[0-9].html"))),
                len(list(folder.glob("L[0-9].html"))))

    with_run, bare = tally(ROOT / set_name / page / "html")
    if with_run or bare:
        return f"-run{RUN_NUMBER}" if with_run >= bare else ""

    set_with_run = set_bare = 0
    for other in PAGES:
        a, b = tally(ROOT / set_name / other / "html")
        set_with_run += a
        set_bare += b

    if set_with_run or set_bare:
        return f"-run{RUN_NUMBER}" if set_with_run > set_bare else ""

    return f"-run{RUN_NUMBER}"


def shot_dir(set_name, page):
    """Screenshot folder, matching whichever spelling already exists."""
    base = ROOT / set_name / page
    plural = base / "screenshots"
    return plural if plural.is_dir() else base / "screenshot"


def html_path(set_name, page, level):
    suffix = detect_naming(set_name, page)
    return ROOT / set_name / page / "html" / f"L{level}{suffix}.html"


def png_path(set_name, page, level):
    suffix = detect_naming(set_name, page)
    return shot_dir(set_name, page) / f"L{level}{suffix}.png"


# ---------------------------------------------------------------------------
# Source pages
# ---------------------------------------------------------------------------

def visible_text(html):
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript", "template", "svg"]):
        tag.decompose()
    for comment in soup.find_all(string=lambda t: isinstance(t, Comment)):
        comment.extract()
    return re.sub(r"\s+", " ", soup.get_text(" ", strip=True))


def source_path(page):
    return SOURCE_CACHE / f"{page}.html"


def fetch_sources(force=False, quiet=False):
    """Download each test page once and cache it.

    Every set and every level is generated from the same cached file. The
    protocol requires identical source HTML across tiers, and a live page can
    change between runs, so refetching per generation would quietly make the
    results incomparable.
    """
    SOURCE_CACHE.mkdir(exist_ok=True)
    problems = []

    for page, url in PAGES.items():
        path = source_path(page)

        if path.exists() and not force:
            if not quiet:
                text = visible_text(path.read_text(encoding="utf-8", errors="ignore"))
                say(f"  {page:<20} cached   {path.stat().st_size:>9,} bytes  "
                    f"{len(text):>7,} chars")
            continue

        say(f"  {page:<20} fetching ...")
        try:
            response = requests.get(
                url, timeout=60,
                headers={"User-Agent": "Mozilla/5.0 (DECO3801 student research project)"},
            )
            response.raise_for_status()
        except Exception as error:
            say(f"  {page:<20} FAILED   {type(error).__name__}: {error}")
            problems.append(page)
            continue

        html = response.text
        text = visible_text(html)
        path.write_text(html, encoding="utf-8")
        say(f"  {page:<20} saved    {len(html):>9,} bytes  {len(text):>7,} chars")

        if len(text) < MIN_SOURCE_TEXT_CHARS:
            say(f"  {page:<20} WARNING  only {len(text)} chars of visible text — this "
                f"page likely needs JavaScript.\n"
                f"  {'':<20}          Save it manually from the browser into "
                f"_source/{page}.html.")
            problems.append(page)

    return problems


def load_source(page):
    path = source_path(page)
    if not path.exists():
        raise FileNotFoundError(f"no cached source for {page}")
    return path.read_text(encoding="utf-8", errors="ignore")


def estimate_tokens(text):
    """Rough estimate. Gemini averages near four characters per token on HTML."""
    return len(text) // 4


def pause_for(tokens):
    """How long to wait after a request of this size to respect the quota."""
    seconds = 60 * tokens / TOKENS_PER_MINUTE
    return int(min(max(seconds * 1.15, MIN_PAUSE), MAX_PAUSE))


# ---------------------------------------------------------------------------
# Run log
# ---------------------------------------------------------------------------

def log_run(set_name, page, level, model, status, seconds, note=""):
    """Append one row to run_log.csv, using the existing column order."""
    header = ["timestamp", "set", "page", "level", "run",
              "model", "status", "seconds", "note"]
    new_file = not RUN_LOG.exists()

    with RUN_LOG.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(header)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
            SETS[set_name]["log_name"], page, level, RUN_NUMBER,
            model, status, int(seconds), note,
        ])


# ---------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------

def strip_code_fence(text):
    match = re.match(r"^```(?:html)?\s*\n(.*)\n```$", text.strip(), re.DOTALL)
    return match.group(1).strip() if match else text.strip()


def call_model(client, model, prompt):
    """One request, backing off on the transient failures we actually hit.

    503 means the model is busy and is worth retrying on a growing delay.
    429 means the quota is spent; Google returns how long to wait, so use that
    value when it is present.
    """
    last_error = None

    for attempt, delay in enumerate([0] + RETRY_DELAYS):
        if delay:
            say(f"      retry {attempt} in {delay}s")
            time.sleep(delay)

        try:
            response = client.models.generate_content(model=model, contents=prompt)
            return strip_code_fence(response.text or "")

        except Exception as error:
            message = str(error)
            last_error = error

            if "429" in message or "RESOURCE_EXHAUSTED" in message:
                match = re.search(r"retryDelay['\"]?:\s*['\"]?(\d+)", message)
                wait = max(int(match.group(1)) if match else 60, 30) + 5
                say(f"      quota spent, waiting {wait}s")
                time.sleep(wait)
                continue

            if "503" in message or "UNAVAILABLE" in message:
                say("      model busy (503)")
                continue

            raise

    raise last_error


def missing_html(only_set=None, only_page=None):
    items = []
    for set_name in SETS:
        if only_set and set_name != only_set:
            continue
        for page in PAGES:
            if only_page and page != only_page:
                continue
            for level in LEVELS:
                path = html_path(set_name, page, level)
                if not path.exists():
                    items.append((set_name, page, level, path))
    return items


def generate_pass(client, model, items, prompts_cache):
    """One attempt at every outstanding item. Returns the number produced."""
    produced = 0

    for index, (set_name, page, level, path) in enumerate(items, start=1):
        say(f"[{index}/{len(items)}] {set_name}  {page}  L{level}")

        if set_name not in prompts_cache:
            try:
                prompts_cache[set_name] = load_prompts(set_name)
            except Exception as error:
                say(f"      cannot load prompts: {error}")
                continue

        try:
            source = load_source(page)
        except FileNotFoundError:
            say(f"      no cached source for {page}, skipping")
            continue

        prompt = PROMPT_TEMPLATE.format(rules=prompts_cache[set_name][level],
                                        content=source)
        tokens = estimate_tokens(prompt)

        started = time.time()
        try:
            result = call_model(client, model, prompt)
        except Exception as error:
            elapsed = time.time() - started
            note = f"{type(error).__name__}: {str(error)[:180]}"
            say(f"      failed after {elapsed:.0f}s — will retry on a later pass")
            log_run(set_name, page, level, model, "error", elapsed, note)
            time.sleep(MIN_PAUSE)
            continue

        elapsed = time.time() - started
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(result, encoding="utf-8")
        log_run(set_name, page, level, model, "ok", elapsed)
        produced += 1
        say(f"      saved {path.name}  {len(result):,} chars  {elapsed:.0f}s")

        if index < len(items):
            wait = pause_for(tokens)
            say(f"      pausing {wait}s")
            time.sleep(wait)

    return produced


def generate(model, passes=DEFAULT_PASSES, only_set=None, only_page=None):
    from google import genai

    api_key, where = find_api_key()
    if not api_key:
        sys.exit(
            "\nGEMINI_API_KEY not found.\n\n"
            "Searched the environment and every .env from this folder upwards.\n"
            "Quickest fix — run this in the same terminal, then try again:\n\n"
            '    export GEMINI_API_KEY="your-key-here"\n'
        )

    say(f"API key from: {where}")
    say(f"Model: {model}")

    client = genai.Client(api_key=api_key)

    for attempt in range(1, passes + 1):
        items = missing_html(only_set, only_page)

        if not items:
            say("\nAll HTML outputs present.")
            return

        say(f"\n--- pass {attempt} of {passes}: {len(items)} outstanding ---\n")
        produced = generate_pass(client, model, items, {})
        say(f"\npass {attempt} produced {produced} of {len(items)}")

        if produced == 0 and attempt < passes:
            say("nothing got through this pass; waiting 120s before the next")
            time.sleep(120)

    remaining = missing_html(only_set, only_page)
    if remaining:
        say(f"\n{len(remaining)} still missing after {passes} passes:")
        for set_name, page, level, _ in remaining:
            say(f"  {set_name}  {page}  L{level}")
        say("\nRun the same command again to keep trying.")


# ---------------------------------------------------------------------------
# Screenshots
# ---------------------------------------------------------------------------

def missing_png(only_set=None, only_page=None):
    items = []
    for set_name in SETS:
        if only_set and set_name != only_set:
            continue
        for page in PAGES:
            if only_page and page != only_page:
                continue
            for level in LEVELS:
                html_file = html_path(set_name, page, level)
                png_file = png_path(set_name, page, level)
                if html_file.exists() and not png_file.exists():
                    items.append((set_name, page, level, html_file, png_file))
    return items


def shots(only_set=None, only_page=None, soft=False):
    """Render a screenshot for every generated HTML that does not have one.

    Separate from generation because screenshots cost no quota. A missing
    browser must never discard an output that quota was already spent on.
    """
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        message = (
            "\nPlaywright is not installed, so no screenshots were rendered.\n"
            "The HTML is safe. Install it and run the shots command on its own:\n\n"
            "    pip install playwright\n"
            "    playwright install chromium\n"
            "    python3 complete_tests.py shots\n\n"
            "Both install lines are needed — the second downloads the browser.\n"
        )
        if soft:
            say(message)
            return
        sys.exit(message)

    items = missing_png(only_set, only_page)
    if not items:
        say("\nEvery generated HTML already has a screenshot.")
        return

    say(f"\n{len(items)} screenshots to render\n")
    rendered = 0

    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch()
        except Exception as error:
            message = (f"\nCould not launch Chromium: {error}\n\n"
                       "Run:  playwright install chromium\n")
            if soft:
                say(message)
                return
            sys.exit(message)

        context = browser.new_context(
            viewport={"width": SHOT_WIDTH, "height": 900},
            device_scale_factor=SHOT_SCALE,
        )

        for index, (set_name, page, level, html_file, png_file) in enumerate(items, 1):
            label = f"[{index}/{len(items)}] {set_name}  {page}  L{level}"
            try:
                tab = context.new_page()
                tab.goto(html_file.resolve().as_uri(),
                         wait_until="networkidle", timeout=45000)
                tab.wait_for_timeout(600)
                png_file.parent.mkdir(parents=True, exist_ok=True)
                tab.screenshot(path=str(png_file), full_page=True)
                tab.close()
                rendered += 1
                say(f"{label}  ->  {png_file.name}")
            except Exception as error:
                say(f"{label}  FAILED: {type(error).__name__}: {error}")

        browser.close()

    say(f"\nRendered {rendered} of {len(items)}.")


# ---------------------------------------------------------------------------
# Status
# ---------------------------------------------------------------------------

def status():
    say("\nLOS test matrix\n")
    say(f"{'':<20}{'L1':<14}{'L2':<14}{'L3':<14}")

    missing_h = missing_p = 0

    for set_name, config in SETS.items():
        prompt_file = ROOT / set_name / config["file"]
        mark = "ok" if prompt_file.exists() else "MISSING"
        say(f"\n{set_name}   (prompts: {config['file']} — {mark})")

        for page in PAGES:
            cells = []
            for level in LEVELS:
                has_html = html_path(set_name, page, level).exists()
                has_png = png_path(set_name, page, level).exists()
                if has_html and has_png:
                    cells.append("html+png")
                elif has_html:
                    cells.append("html only")
                    missing_p += 1
                else:
                    cells.append("--")
                    missing_h += 1
                    missing_p += 1
            suffix = detect_naming(set_name, page) or "(bare)"
            say(f"  {page:<18}" + "".join(f"{c:<14}" for c in cells) + f"  {suffix}")

    cached = [p for p in PAGES if source_path(p).exists()]
    say(f"\nSource pages cached: {len(cached)}/{len(PAGES)}"
        + (f" ({', '.join(cached)})" if cached else ""))
    say(f"Missing HTML: {missing_h}")
    say(f"Missing PNG:  {missing_p}\n")


# ---------------------------------------------------------------------------
# Unattended run
# ---------------------------------------------------------------------------

def run_everything(model, passes, only_set=None, only_page=None):
    started = datetime.now()
    say(f"\nStarted {started:%Y-%m-%d %H:%M:%S}")

    say("\n=== sources ===")
    problems = fetch_sources()
    if problems:
        say(f"\nPages with a problem: {', '.join(problems)}")
        say("Generation will skip anything without a usable cached source.")

    say("\n=== generating HTML ===")
    generate(model, passes, only_set, only_page)

    say("\n=== rendering screenshots ===")
    shots(only_set, only_page, soft=True)

    say("\n=== final state ===")
    status()

    elapsed = datetime.now() - started
    say(f"Finished {datetime.now():%H:%M:%S} (took {elapsed})\n")


# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Complete the LOS test matrix without changing the layout")
    parser.add_argument("command",
                        choices=["status", "run", "fetch", "generate", "shots"])
    parser.add_argument("--model", default=DEFAULT_MODEL,
                        help=f"model to use (default {DEFAULT_MODEL})")
    parser.add_argument("--passes", type=int, default=DEFAULT_PASSES,
                        help=f"retry sweeps for failures (default {DEFAULT_PASSES})")
    parser.add_argument("--set", dest="only_set", choices=list(SETS),
                        help="limit to one prompt set")
    parser.add_argument("--page", dest="only_page", choices=list(PAGES),
                        help="limit to one page")
    parser.add_argument("--force", action="store_true",
                        help="fetch: re-download even if cached")
    args = parser.parse_args()

    if args.command == "status":
        status()
    elif args.command == "run":
        run_everything(args.model, args.passes, args.only_set, args.only_page)
    elif args.command == "fetch":
        fetch_sources(force=args.force)
    elif args.command == "generate":
        generate(args.model, args.passes, args.only_set, args.only_page)
    else:
        shots(args.only_set, args.only_page)


if __name__ == "__main__":
    main()
