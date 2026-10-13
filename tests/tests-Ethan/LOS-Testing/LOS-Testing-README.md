# Level-of-Simplification (LOS) Testing

Output testing of the webpage simplification prompts.
Owner: Ethan (Yiwen Pan)

---

## Why this is tested this way

The simplification prompt is where this product's behaviour is decided. The backend passes the page HTML and a set of rules to a language model, and the model writes the page that the user reads. There is no deterministic function to unit test — the same page can produce a different result on every run — so the prompt is verified by measuring its output.

Three things are measured, and a good result in one cannot make up for a failure in another:

| Dimension | Measure | Why |
|---|---|---|
| Reading grade | Flesch-Kincaid | Each level has a target grade; this checks whether it hits it |
| Visual complexity | pyaesthetics | Levels should be visibly different, not just worded differently |
| Key facts | Manual check against a list per page | A page can score well on readability by deleting the information the reader came for |

The third check exists because the first two cannot catch it. Replacing a list of road closures with "some roads will close" shortens sentences, uses common words, and scores well — while telling the reader nothing.

---

## Folder layout

```text
LOS-Testing/
├── websites.md                       the four test pages and why each was chosen
├── ethan-test-plan/
│   ├── ethan-test-plan.md            what is tested and the writing rules behind the prompts
│   ├── ethan-test-protocol.md        how each run is done, and the pass criteria
│   └── ethan-test-plan-images/
├── originals/                        baseline capture of each page, HTML and screenshot
│   ├── metrosouth/
│   ├── riverfire/
│   ├── linux-man/
│   └── servicesaustralia/
├── ethan-test-result/
│   ├── complete_tests.py             generation and screenshot harness
│   ├── _source/                      cached source HTML used for every run
│   ├── pilot/
│   │   ├── Prompt1/                  Ethan v1 prompts + outputs
│   │   └── Prompt2/                  Michael's prompts + outputs
│   └── main-round/                   Ethan v2 prompts + outputs + report
├── ethan-testing-report.md           results and analysis
├── prompts_Ethan_v2.py               current prompt set
├── prompts-michael.md
└── run_prompt_tests.py               earlier harness
```

Each page folder holds `html/` and `screenshot/` with one file per level.

---

## Test pages

Four pages, chosen to cover different kinds of difficulty. Rationale for each is in `websites.md`.

| Page | Type | What it tests |
|---|---|---|
| Metro South outpatient appointments | Medical process | A multi-step process written as continuous prose, with conditions and exclusions that are easy to lose when simplified |
| Riverfire 2026 | Event / leisure | Dense checkable facts — aircraft, dates, times, venues, road closures — plus a sponsor section irrelevant to the reader's task |
| Linux man page (printf) | Technical reference | Near-worst case: heavy jargon, dense formatting, no images |
| Services Australia school years | Government service | Eligibility information where ages must survive exactly |

The set deliberately includes an event page. People with aphasia do not only use government and medical sites; someone wanting to know when the jets fly over at Riverfire has to read that page too.

---

## Prompt versions tested

| Set | Prompts | Status |
|---|---|---|
| `pilot/Prompt1` | `prompts_Ethan.py` | First version. Superseded. |
| `pilot/Prompt2` | `prompts-michael.md` | Michael's version, run on the same pages for comparison. |
| `main-round` | `prompts_Ethan_v2.py` | **Current.** Revised after the Week 7 expert review. |

Running all three over the same pages makes the comparison direct: same source HTML, same model, same metrics, only the rules change.

---

## Controlled conditions

- **One source snapshot per page.** Each page is downloaded once into `_source/` and every set and every level is generated from that same file. A live page can change between runs, which would quietly make results incomparable.
- **Same model throughout:** `gemini-3.6-flash`.
- **Same screenshot conditions** for every capture, so the visual metrics can be compared.
- **Outputs are never edited by hand.** What the model returned is what is stored.

`complete_tests.py` enforces most of this. It is resumable — every output is written to disk as it arrives and the script skips anything already present, so an interrupted run continues by running it again. Pauses between calls are sized from each page's token count to stay inside the API rate limit, and quota and service errors are retried rather than aborting the batch.

---

## Current coverage

| Set | Complete | Missing |
|---|---|---|
| `pilot/Prompt1` | 12 / 12 | — |
| `pilot/Prompt2` | 11 / 12 | servicesaustralia, one level |
| `main-round` | 8 / 12 | linux-man L1 and L2, servicesaustralia L2 and L3 |

The current prompt set has the thinnest coverage of the three. Generation stopped when the free-tier API daily quota was exhausted; see Limitations.

`_source/` holds three of the four pages. The Linux man page download timed out and its baseline in `originals/` was captured separately.

---

## Pass criteria

Defined in `ethan-test-protocol.md` section 6. In short, an output passes only when readability improves **and** the key facts survive **and** the expert's layout requirements are met. A lower reading grade achieved by deleting information is a failure, not a success.

---

## Results

`ethan-testing-report.md` holds the analysis: reading grades against target, visual complexity ordering across levels, key-fact survival, and what the findings mean for the expert review.

---

## Limitations

- **The API quota, not the method, set the coverage.** The free tier allows 250,000 input tokens per minute and has a daily cap. A single Riverfire request is close to the per-minute limit on its own. Four outputs are still missing from the current prompt set for this reason.
- **One run per level.** The protocol calls for repeat runs to show how much the model varies between calls. There is one run per combination, so run-to-run variation is not measured.
- **Key-fact checking is manual.** It depends on the fact list written for each page before testing, so a fact nobody thought to list is a fact nobody checked.
- **Reading grade is a proxy.** Flesch-Kincaid measures sentence and word length. It does not measure whether a person with aphasia understands the result.

---

## Related evaluation

| Where | What |
|---|---|
| `tests/expert-evaluation/` | Expert review protocol, participant handouts, Week 7 findings |
| `evidence/user-testing/` | Fifteen student usability sessions and the analysis |
| `tests/accessibility/` | WCAG audit of the simplified output |

---

## What is not covered here

This folder tests the **output** of the simplification. It does not test the software around it.

There are no unit tests, no integration tests, and no automated test run. The boundary most worth covering is the contract between the extension and the backend: the extension sends `{ text }` to `/simplify` and expects `{ simplified }` back, and either side can change that shape and break the other with nothing to catch it.
