# Output Quality Testing

Tests of **what the model writes**: the simplified pages that users read.
Owner: Ethan (Yiwen Pan)

The code around the model is tested in `tests/backend`, `tests/frontend` and `tests/integration`. Those tests use a fake model. This folder tests the real model output.

---

## Why it is tested this way

The model gives a slightly different page every time, so there is no single correct output to check against. Instead, every output is **measured**, in four ways:

| Check | Measure | Why |
|---|---|---|
| Reading grade | Flesch-Kincaid (`textstat`) | Each level has a target grade |
| Page content | Counts of headings, lists, links and images | Shows how the layout changes and what was removed |
| Key facts | Manual check against a fact list for each page | A page can score well just by deleting information |
| Accessibility | axe, an automated WCAG checker | An accessibility tool must not create new barriers |

The key-fact check is the reason the other numbers can be trusted. Replacing a list of road closures with "some roads will close" scores well on reading grade but tells the reader nothing.

---

## Folder layout

```text
output-quality/
├── README.md                     this file
├── requirements.txt              Python packages for everything below
├── websites.md                   the four test pages and why each was chosen
├── measure_metrics.py            measures every page → ethan-test-result/metrics.csv
├── accessibility_audit.py        runs axe on every page → accessibility/
├── ethan-testing-report.md       pilot round report (2 pages)
├── ethan-test-plan/
│   ├── ethan-test-plan.md        what is tested and the writing rules behind the prompts
│   ├── ethan-test-protocol.md    how each run is done and the pass criteria
│   └── ethan-test-plan-images/
├── originals/                    each original page, HTML and screenshot
├── ethan-test-result/
│   ├── complete_tests.py         generates the outputs and screenshots (uses the API)
│   ├── metrics.csv               measurements for all 37 pages
│   ├── prompt-version-comparison.md   main report: v1 vs Michael's vs v2
│   ├── _source/                  saved copy of each source page, used for every run
│   ├── pilot/Prompt1/            v1 prompts and outputs
│   ├── pilot/Prompt2/            Michael's prompts and outputs
│   └── main-round/               v2 prompts, outputs and report
└── accessibility/
    ├── audit-results.md          accessibility report
    ├── axe-results.csv           one row per problem found
    └── raw/                      full axe output for each page
```

Each page folder holds `html/` and `screenshot/`, with one file per level.

---

## Test pages

Four real pages, each hard in a different way. The full reasons are in `websites.md`.

| Page | Type | What it tests |
|---|---|---|
| Metro South outpatient appointments | Health | A multi-step process with a rule that is easy to lose: interpreters must be professionals, not family |
| Riverfire 2026 | Event | Many exact facts (dates, times, aircraft, places) plus a sponsor section the reader does not need |
| Linux `printf` manual | Technical | Near worst case: heavy jargon, dense text, no images |
| Services Australia school years | Government | Eligibility rules where ages must stay exactly right |

The event page is there on purpose. People with aphasia do not only use health and government sites.

---

## Prompt versions

| Set | Prompt file | Who | Status |
|---|---|---|---|
| `pilot/Prompt1` | `prompts_Ethan.py` | Ethan | First version |
| `pilot/Prompt2` | `prompts-michael.md` | Michael | Run on the same pages for comparison |
| `main-round` | `prompts_Ethan_v2.py` | Ethan | **Current.** Rewritten after the Week 7 and Week 9 expert reviews. Now in `src/backend/prompts.py` |

All three sets use the same saved source pages and the same model, so only the prompt changes.

**Level numbers.** Level 1 is Simple (most simplified) and level 3 is Complex (least simplified), as in the extension. The pilot report (`ethan-testing-report.md`) was written before this was agreed and uses the opposite order.

---

## Pass criteria

From issue #85. A result is a pass if it is within 0.5 of the target.

| Level | Target grade | Pass range |
|---|---|---|
| L1 Simple | 2–3 | 1.5–3.5 |
| L2 Standard | 5 | 4.5–5.5 |
| L3 Complex | 6–8 | 5.5–8.5 |

The three levels must also come out in order (Simple easiest), and the key facts for the page must survive. Full criteria are in `ethan-test-plan/ethan-test-protocol.md`, section 6.

---

## How to run

```bash
cd tests/output-quality
pip install -r requirements.txt
playwright install chromium
```

**Measure the pages** (no API, about 10 seconds):

```bash
python3 measure_metrics.py
```

**Accessibility audit** (no API, about 3 minutes):

```bash
python3 accessibility_audit.py check      # are the packages installed?
python3 accessibility_audit.py run        # audit all 37 pages
python3 accessibility_audit.py summary    # print the results again
```

**Generate new outputs.** This uses the Gemini API and needs `GEMINI_API_KEY` in your environment or in a `.env` file:

```bash
cd ethan-test-result
python3 complete_tests.py status          # what is done and what is missing
python3 complete_tests.py run             # fill in everything missing
```

`complete_tests.py` never overwrites an existing output. It saves each output as soon as it arrives, waits between calls to stay under the free-tier limit, and retries when the service is busy. It can be stopped and started again at any time.

---

## Controlled conditions

- **One saved copy per page.** Every set and level is generated from the same file in `_source/`. A live page can change between runs.
- **Same model throughout:** `gemini-3.6-flash`.
- **Same screenshot size** for every capture: 1280 px wide.
- **Outputs are never edited by hand.** What the model returned is what is stored.

---

## Coverage

| Set | Outputs | Notes |
|---|---|---|
| v1 | 12 / 12 | |
| Michael | 8 usable | The Linux outputs are left out: L2 is byte-for-byte the same file as v1's, so they were probably copied, not generated. Services Australia L3 is missing |
| v2 | 8 / 12 | Missing Linux L1 and L2, and Services Australia L2 and L3 |

Generation stopped when the free API quota ran out. A single Riverfire request is close to the per-minute limit on its own.

---

## Results

Full results are in `ethan-test-result/prompt-version-comparison.md` and `accessibility/audit-results.md`.

**Reading grade**
- Only **4 of 31** outputs reached their target grade. L1 never did; the closest was 3.7.
- All three prompt sets missed in the same way. This suggests the grade 2–3 target cannot be reached on pages full of names and dates, rather than one prompt being badly written.
- The levels came out in the right order in **8 of 9** cases.

**Content**
- Every version removed **all images** and most links. On Riverfire, 93 links became 2.
- v2 was better than v1 on the hardest pages, but worse on Riverfire, where it turned lists of dates into long paragraphs.

**Accessibility (37 pages)**

| | Critical | Serious | Moderate |
|---|---|---|---|
| Original pages | 3 | 4 | 4 |
| v1 | 0 | 3 | 18 |
| Michael | 0 | 2 | 13 |
| v2 (current) | 0 | 1 | 15 |

- The critical problems disappeared mainly because images were deleted, not fixed. This should not be reported as an improvement.
- The simplified pages lose the landmark structure of the original (such as `<main>`), which screen readers use to jump to the content.
- v2's one serious problem is links shown by colour only. In Week 11, Dr Worthy advised no underline (underlines make text harder to read for people with aphasia), with colour **and** an icon in front of each link. axe cannot detect the icon, so this is a limit of automated testing once the icon is added.

---

## Limitations

- **Quota, not method, set the coverage.** v2 has 8 of 12 outputs.
- **Mostly one run per output.** Where a page was run twice, the layout changed a lot (2 headings one time, 14 the next), so these results are one sample, not a fixed property.
- **Reading grade is only a proxy.** It measures word and sentence length, not whether a person with aphasia understands the page.
- **Key facts were checked by hand,** against a list written by one person. A fact nobody listed was not checked.
- **axe checks only part of WCAG.** A full check needs a manual review.
- **The Linux original timed out when downloaded,** so its baseline was saved separately and it has no before-and-after accessibility comparison.

---

## Related evaluation

| Where | What |
|---|---|
| `tests/backend/`, `tests/frontend/`, `tests/integration/` | Automated tests of the code |
| `evidence/user-testing/student-evaluation/` | Student usability sessions and analysis |
| `design/expert-evaluation/` | Expert reviews (Weeks 7, 9 and 11) |
