# Tests

This folder holds two kinds of tests. The code tests check the extension and the server with a test model, so Gemini and OpenAI are not called. Output-quality tests measure the pages the real model writes.

The product code is left as it is. `src/backend`, `src/frontend/ChromeExtension`, Nginx, Docker, and `.env` are not edited in order to run the code tests.

## Code tests

Each suite has a note with the purpose, the file for each case, the result table, and the conclusion from the 22 October 2026 run.

| Folder | Note | Files | What it checks | Result |
| --- | --- | --- | --- | --- |
| [`backend/`](backend/) | [`backendTesting.md`](backend/backendTesting.md) | `testApi.py`, `testContracts.py`, `testProviders.py`, `testService.py`, `testErrors.py`, `testPrompts.py` | A bad request never reaches a provider. A failure becomes one HTTP status, and the detail does not contain the key or the exception text. The mock returns the input HTML. Each level's prompt is that level's rules plus the page HTML. | 35 passed. 156 statements, 2 missed, 99% |
| [`frontend/`](frontend/) | [`frontendTesting.md`](frontend/frontendTesting.md) | `fe.test.js`, `background.test.mjs` | Panel sentences, levels 1 to 3, the block list, the cache, and the 250,000-character size limit. The service worker sends only `text`, `level`, and `provider`. | 17 passed |
| [`integration/`](integration/) | [`integrationTesting.md`](integration/integrationTesting.md) | `testSimplifyResponse.py`, `testExtensionBackend.py`, `testDeploymentConfig.py` | The fields the extension sends are the fields the API accepts, and `simplified` is the field read back. A 250,000-character body comes back whole. The port, body limit, and timeout in nginx, Compose, and the Dockerfile match. | 8 passed. INT-06 and INT-07 were not run |

`fe.test.js` is a copy of the panel sentences, the level clamp, the block list, the cache key, and the page-size check. `background.test.mjs` loads the real `background.js` with fake Chrome, IndexedDB, and `fetch`. INT-06 is a selection rule and has no run until `simplified`, `provider`, or `BLOCKED_SITES` changes. INT-07 is the browser check on Australia Post and was not run.

Evidence from that run: `backend/coverage-report.txt`, `frontend/test-run.txt`, and `integration/test-run.txt`.

### How to run

From the repository root. Backend and integration are separate commands. Each has its own `pytest.ini`, and `python_files = test*.py` so the camelCase modules are collected.

```text
pip install -r src/backend/requirements.txt -r tests/backend/requirements-dev.txt
python -m pytest tests/backend --cov=api --cov=services --cov=contracts --cov=llm --cov=prompts --cov-config=tests/backend/.coveragerc --cov-report=term-missing --cov-report=html:tests/backend/coverage-html
python -m pytest tests/integration
node --test tests/frontend/fe.test.js tests/frontend/background.test.mjs
```

`tests/frontend/package.json` runs the same two frontend files with `npm test`. That script needs `node` on the path. The frontend tests install no packages.

## Output quality

[`output-quality/`](output-quality/) measures the page a person would read. The model writes a slightly different page each time, so the output is measured instead of matched to one correct answer. Owner: Ethan (Yiwen Pan). Three prompt versions were run on four real pages, at all three levels.

| Check | How |
| --- | --- |
| Reading grade | Flesch-Kincaid (`textstat`) |
| Page content | Counts of headings, lists, links, and images |
| Key facts | A manual check against a fact list for each page |
| Accessibility | axe, an automated WCAG check |

4 of 31 outputs reached the target reading grade. The three levels came out in the right order in 8 of 9 cases. Every prompt version removed all images and most links. Across 37 pages, the current prompt has no critical accessibility problem and one serious problem: links shown by colour only. In Week 11, Dr Worthy advised keeping one main image at the top, and marking links with colour and an icon.

Full results are in `output-quality/ethan-test-result/prompt-version-comparison.md` and `output-quality/accessibility/audit-results.md`.

```text
cd tests/output-quality
pip install -r requirements.txt
playwright install chromium
python measure_metrics.py
python accessibility_audit.py run
```

Those two commands do not call the API. Generating new outputs needs `GEMINI_API_KEY`. Details are in [`output-quality/README.md`](output-quality/README.md).

These checks do not show whether a person with aphasia understands the page. Most page-and-level pairs were measured once, because the free API quota ran out. The current prompt has 8 of 12 outputs. The axe check covers only part of WCAG.

## Other records

[`technical-testing/`](technical-testing/) holds hand checks of ad-heavy pages, very long pages, very short pages, pages in other languages, and Google Docs. [`archive/`](archive/) holds earlier prompt experiments. `output-quality/` replaces that archive.
