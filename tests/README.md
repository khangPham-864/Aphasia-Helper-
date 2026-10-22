# Tests

This folder holds every test of the Aphasia Helper: automated tests of the code, and measurement of what the AI model writes.

User and expert evaluation are kept elsewhere: student sessions are in `evidence/user-testing/`, and expert reviews are in `design/expert-evaluation/`.

---

## Testing strategy

The system has two very different parts, so they are tested in different ways.

**Our code is deterministic.** The same input always gives the same result, so it is checked with normal automated tests. These use a fake model, so they need no API key, spend no tokens and give the same result every time.

**The model's output is not.** The same page gives a slightly different result every run, so there is no single correct answer to compare against. Instead, every output is measured: reading grade, page content, key facts and accessibility.

| Folder | What it tests | How | Result |
|---|---|---|---|
| [`backend/`](backend/) | FastAPI backend: input checks, error handling, provider choice, prompt wiring | Automated (pytest) | 72 tests pass, 98% line coverage |
| [`frontend/`](frontend/) | Extension service worker: request, block list, size limit, cache | Automated (Node test runner) | 39 tests pass, 96% line coverage of `background.js` |
| | Side panel and page script: buttons, Auto, levels, messages | Manual test cases in Chrome | `frontend/manual-test-cases.md` |
| [`integration/`](integration/) | Extension, gateway and backend working together | Automated (pytest, real server with a fake model) | 22 tests pass; 1 optional Docker test |
| [`output-quality/`](output-quality/) | What the model writes: reading grade, content kept, key facts | Measurement over 4 real pages and 3 prompt versions | 4 of 31 outputs met the reading target; levels in order in 8 of 9 cases |
| [`output-quality/accessibility/`](output-quality/accessibility/) | Whether the output creates new accessibility barriers | Automated WCAG check (axe) over 37 pages | No critical problems in the output; one serious problem with the current prompt, with a fix agreed with the expert |

Manual technical testing of special cases is in [`technical-testing/`](technical-testing/):
- `technical-testing/ad-page-Testing/`: ad-heavy pages (Khang)
- `technical-testing/stress-testing/`: very long pages, very short pages, non-English pages and Google Docs (Michael)

---

## How to run

Each folder has its own README with full details. From the repo root:

```bash
# Backend
pip install -r src/backend/requirements.txt -r tests/backend/requirements-dev.txt
pytest tests/backend

# Integration
pip install -r tests/integration/requirements.txt
pytest tests/integration

# Frontend (Node.js 20 or later)
cd tests/frontend && npm install && npm test && cd ../..

# Output quality (measuring needs no API; generating new outputs needs GEMINI_API_KEY)
cd tests/output-quality
pip install -r requirements.txt && playwright install chromium
python3 measure_metrics.py
python3 accessibility_audit.py run
```

Run `backend` and `integration` as two separate commands, because each has its own setup.

None of the automated tests calls a real model. API keys are cleared before the tests start, so a local `.env` with real keys is never used.

---

## What the tests found

**Code.** All automated tests pass. Writing them also showed three small issues, recorded in `backend/README.md`:
- A missing API key returns a general "unexpected error".
- The `LLM_PROVIDER` setting is mostly unused.
- Any client can choose which model is used.

**Model output.**
- The three levels come out in the right order.
- The Simple level never reached its grade 2–3 target. This is probably because names and dates must be kept exactly.
- Every prompt version removed all images and most links.
- The accessibility check found that the output looks better than the original mainly because images and links were deleted, not fixed.

Full results are in `output-quality/ethan-test-result/prompt-version-comparison.md` and `output-quality/accessibility/audit-results.md`.

---

## Limitations

- **No testing with people with aphasia.** These tests show that the code works and how the output changes. They cannot show that people with aphasia understand the result.
- **Model output was mostly measured once per page and level,** because the free API quota ran out. The layout can change a lot between runs.
- **The side panel and page script are tested by hand,** because they run on live web pages inside Chrome.
- **Automated accessibility checks cover only part of WCAG.** A full check needs a manual review.

---

## Earlier work

[`archive/`](archive/) holds early prompt experiments from before the test protocol was agreed (`CHENGMING_Testing/` and `LOS Testing using Gemini/`). They are kept for the record and have been replaced by `output-quality/`.
