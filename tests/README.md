# Tests

This folder holds the tests for Aphasia Helper. The code around the model is checked with automated tests that never call Gemini or OpenAI. What the real model writes is measured separately in `output-quality/`.
This folder holds the tests of the Aphasia Helper.

## Code tests

Each of the three suites has a note with the purpose, the file for each case, the result table, and a conclusion from the 22 October 2026 run.

| Folder | Note | What it checks | Run on 22 October 2026 |
| --- | --- | --- | --- |
| [`backend/`](backend/) | [`backendTesting.md`](backend/backendTesting.md) | Request checks, the service, error mapping, the provider factory, prompt wiring, and `POST /simplify` | 35 passed. 156 statements, 2 missed, 99% |
| [`frontend/`](frontend/) | [`frontendTesting.md`](frontend/frontendTesting.md) | Panel sentences, the slider, the block list, the cache, and the body `background.js` sends | 17 passed |
| [`integration/`](integration/) | [`integrationTesting.md`](integration/integrationTesting.md) | The fields the extension sends and the API accepts, a large body, and the port, body limit, and timeout in nginx, Compose, and the Dockerfile | 8 passed. INT-06 and INT-07 were not run |

The product code is left as it is. `src/backend`, `src/frontend/ChromeExtension`, Nginx, Docker, and `.env` are not edited in order to run these tests.

**Backend.** Cases are split by the code they touch: `testApi.py`, `testContracts.py`, `testProviders.py`, `testService.py`, `testErrors.py`, and `testPrompts.py`. A bad request does not reach a provider. A provider failure becomes one HTTP status, and the `detail` does not contain the key or the exception text. The mock returns the input HTML. Gemini and OpenAI are fakes, so the prompt can be checked without a live call. `tests/backend/conftest.py` adds `src/backend` to the import path and clears the provider cache before each test. The text coverage report is `backend/coverage-report.txt`. The HTML report is `backend/coverage-html/index.html`. The two missed lines are the import-failure branch in `api/errors.py`.

**Frontend.** FE-01 through FE-09 are a copy of the panel sentences, the level clamp, the block list, the cache key, and the page-size check, in `fe.test.js`. FE-10 through FE-17 load the real `background.js` from `background.test.mjs`, with fake Chrome, IndexedDB, and `fetch`. The extension source is not changed. The log is `frontend/test-run.txt`.

**Integration.** INT-01 through INT-05 use `TestClient` in `testSimplifyResponse.py`. INT-08 and INT-09 are in `testExtensionBackend.py`. INT-10 reads `background.js`, `manifest.json`, `docker-compose.yaml`, `deployment/nginx.conf`, the Dockerfile, and `.gitignore` from `testDeploymentConfig.py`. INT-06 is a selection rule and has no run until `simplified`, `provider`, or `BLOCKED_SITES` changes. INT-07 is the browser hop on Australia Post and was not run. The log is `integration/test-run.txt`.
## Output quality testing

Folder: [`output-quality/`](output-quality/)
Owner: Ethan (Yiwen Pan)

### What it tests

The page the user reads is written by the AI model. The model gives a slightly different page on every run, so there is no single correct answer to check against. Instead, every output is **measured**:

| Check | How | Why |
|---|---|---|
| Reading grade | Flesch-Kincaid (`textstat`) | Each level has a target grade |
| Page content | Counts of headings, lists, links and images | Shows how the layout changes and what was removed |
| Key facts | Manual check against a fact list for each page | A page can score well just by deleting information |
| Accessibility | axe, an automated WCAG checker | An accessibility tool must not create new barriers |

Three prompt versions (v1, Michael's and v2) were run on the same four real pages (health, event, technical and government), at all three levels.

### Results

- Only **4 of 31** outputs reached their target reading grade. The Simple level never did, probably because names and dates must be kept exactly.
- The three levels came out in the right order in **8 of 9** cases.
- Every prompt version removed **all images** and most links. On Riverfire, 93 links became 2.
- Accessibility (37 pages): the current prompt has no critical problems and one serious problem (links shown by colour only). The output looks better than the original mainly because images and links were deleted, not fixed.
- In Week 11, Dr Worthy reviewed these results. He advised keeping one main image at the top, and marking links with colour **and** an icon instead of an underline. These are recorded as future work.

From the repository root. Run backend and integration as two commands. Each folder has its own `pytest.ini`.

```text
pip install -r src/backend/requirements.txt -r tests/backend/requirements-dev.txt
python -m pytest tests/backend --cov=api --cov=services --cov=contracts --cov=llm --cov=prompts --cov-config=tests/backend/.coveragerc --cov-report=term-missing --cov-report=html:tests/backend/coverage-html
python -m pytest tests/integration
node --test tests/frontend/fe.test.js tests/frontend/background.test.mjs
```

`tests/frontend/package.json` runs the same two frontend files with `npm test`. That script needs `node` on the path. The frontend tests install no packages.

## Output of the real model

[`output-quality/`](output-quality/) measures pages the real model writes: reading grade, content kept, key facts, and an axe accessibility check. Those runs are separate from the three suites above, and they can call the API. The method and the reports are in `output-quality/README.md`.

Manual checks of special pages are in [`technical-testing/`](technical-testing/): ad-heavy pages, and very long pages, very short pages, non-English pages, and Google Docs.

[`archive/`](archive/) holds earlier prompt experiments. `output-quality/` replaces them.
Full results:
- `output-quality/ethan-test-result/prompt-version-comparison.md`
- `output-quality/accessibility/audit-results.md`

### How to run

```bash
cd tests/output-quality
pip install -r requirements.txt
playwright install chromium

python3 measure_metrics.py            # reading grade and page counts, no API needed
python3 accessibility_audit.py run    # WCAG check, no API needed
```

Generating new outputs uses the Gemini API and needs `GEMINI_API_KEY`. Full details are in [`output-quality/README.md`](output-quality/README.md).

### Limitations

- **No testing with people with aphasia.** Reading grade measures word and sentence length, not whether a person with aphasia understands the page.
- **Mostly one run per page and level,** because the free API quota ran out. The layout can change a lot between runs.
- **The current prompt (v2) has 8 of 12 outputs.**
- **Automated accessibility checks cover only part of WCAG.** A full check needs a manual review.
