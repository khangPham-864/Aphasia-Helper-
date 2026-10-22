# Third-Party Dependencies, APIs and Licences

Inventory of every third-party library, service, tool and asset used by the Aphasia Helper prototype and its test suites. Versions are the minimums declared in each `requirements.txt` / `package.json`; the "tested with" column is the version installed in the team's development environment at submission.

All extension code (`src/frontend/ChromeExtension/`) and all backend application code (`src/backend/`) is original team work. The extension has **no third-party runtime libraries** — it uses only the browser's built-in Chrome Extension (Manifest V3) APIs.

---

## 1. Backend runtime — `src/backend/requirements.txt`

Installed into the backend Docker image and required to run the prototype.

| Package | Declared | Tested with | Licence | Used for |
|---|---|---|---|---|
| [FastAPI](https://github.com/fastapi/fastapi) | `>=0.110.0` | 0.141.1 | MIT | HTTP API framework (`/health`, `/simplify`) |
| [Starlette](https://github.com/encode/starlette) | (via FastAPI) | 1.6.0 | BSD-3-Clause | ASGI toolkit under FastAPI; CORS middleware |
| [Uvicorn](https://github.com/encode/uvicorn) `[standard]` | `>=0.28.0` | 0.52.4 | BSD-3-Clause | ASGI server |
| [Pydantic](https://github.com/pydantic/pydantic) | `>=2.6.0` | 2.13.4 | MIT | Request/response contracts and validation |
| [google-genai](https://github.com/googleapis/python-genai) | `>=1.0.0` | 2.20.0 | Apache-2.0 | Gemini API client (`llm/gemini.py`) |
| [openai](https://github.com/openai/openai-python) | unpinned | 3.24.0 | Apache-2.0 | OpenAI API client (`llm/openai.py`) |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | `>=1.0.1` | 1.2.3 | BSD-3-Clause | Loads `.env` configuration (`core/config.py`) |

Notable transitive dependencies pulled in by the above (all permissive): `httpx` (BSD-3-Clause), `anyio` (MIT), `uvloop` (MIT / Apache-2.0), `httptools` (MIT), `watchfiles` (MIT), `websockets` (BSD-3-Clause), `pydantic-core` (MIT), `requests` (Apache-2.0).

## 2. Infrastructure and runtimes

| Component | Version | Licence | Used for |
|---|---|---|---|
| [Python](https://www.python.org/) | 3.10+ (image: 3.12) | PSF License 2.0 | Backend runtime |
| [`python:3.12-slim`](https://hub.docker.com/_/python) Docker image | 3.12-slim | PSF + Debian package licences | Backend container base (`src/backend/Dockerfile`) |
| [nginx](https://nginx.org/) (`nginx:alpine` image) | latest alpine | BSD-2-Clause | Reverse-proxy gateway on port 8080 (`deployment/nginx.conf`) |
| [Docker](https://www.docker.com/) / Docker Compose | — | Apache-2.0 (Engine/Compose) | Local deployment (`docker-compose.yaml`) |
| [Node.js](https://nodejs.org/) | 20+ | MIT | Runs the frontend test suite only |
| Google Chrome / Microsoft Edge | current | Proprietary (Chromium: BSD-3-Clause) | Hosts the Manifest V3 extension |

## 3. External APIs and services

Page HTML is sent to the selected provider for simplification. No API keys are stored in the extension; keys live only in the backend `.env`.

| Service | Default model | Terms | Used for |
|---|---|---|---|
| [Google Gemini API](https://ai.google.dev/) | `GEMINI_MODEL` (default `gemini-3.5-flash`) | [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms) | Default simplification provider |
| [OpenAI API](https://platform.openai.com/) | `OPENAI_MODEL` (default `gpt-4o-mini`) | [OpenAI Terms of Use](https://openai.com/policies/terms-of-use) / [Services Agreement](https://openai.com/policies/services-agreement) | Alternative provider ("ChatGPT" in Settings) |

## 4. Test and evaluation dependencies (not shipped with the prototype)

### Backend tests — `tests/backend/requirements-dev.txt`

| Package | Declared | Licence | Used for |
|---|---|---|---|
| [pytest](https://github.com/pytest-dev/pytest) | `>=8.0` | MIT | Test runner |
| [pytest-cov](https://github.com/pytest-dev/pytest-cov) | `>=5.0` | MIT | Coverage reports (`coverage-report.txt`) |
| [httpx](https://github.com/encode/httpx) | `>=0.27` | BSD-3-Clause | FastAPI `TestClient` transport |

### Integration tests — `tests/integration/requirements.txt`

| Package | Declared | Licence |
|---|---|---|
| pytest | `>=8.0` | MIT |
| httpx | `>=0.27` | BSD-3-Clause |

### Frontend tests — `tests/frontend/package.json`

| Package | Declared | Licence | Used for |
|---|---|---|---|
| [fake-indexeddb](https://github.com/dumbmatter/fakeIndexedDB) | `^6.2.0` | Apache-2.0 | In-memory IndexedDB for testing the page cache in `background.js` |
| Node.js built-in test runner (`node --test`) | Node 20+ | MIT | Test runner and coverage |

### Output-quality evaluation — `tests/output-quality/requirements.txt`

| Package | Declared | Licence | Used for |
|---|---|---|---|
| google-genai | `>=1.0.0` | Apache-2.0 | Generating test outputs |
| [requests](https://github.com/psf/requests) | `>=2.31` | Apache-2.0 | Fetching test pages |
| [beautifulsoup4](https://www.crummy.com/software/BeautifulSoup/) | `>=4.12` | MIT | Extracting text from HTML for metrics |
| python-dotenv | `>=1.0.1` | BSD-3-Clause | API key loading |
| [textstat](https://github.com/textstat/textstat) | `==0.7.3` (pinned) | MIT | Readability scores (Flesch–Kincaid etc.) |
| [Playwright for Python](https://github.com/microsoft/playwright-python) | `>=1.40` | Apache-2.0 | Headless Chromium screenshots |
| [axe-playwright-python](https://github.com/pamelafox/axe-playwright-python) | `>=0.1.4` | MIT | Accessibility audits |
| [axe-core](https://github.com/dequelabs/axe-core) (engine used by the above) | — | MPL-2.0 | WCAG rule engine |

### Archived visual metrics — `tests/archive/CHENGMING_Testing/visual_metrics.py`

| Package | Licence | Note |
|---|---|---|
| [pyaesthetics](https://github.com/Gabrock94/pyaesthetics) | GPL-3.0 | Used only by a standalone evaluation script run locally. It is not imported by, linked to or distributed with the prototype, so GPL obligations do not extend to the project code. Not listed in a requirements file; install separately to re-run. |

## 5. Assets

| Asset | Location | Source | Licence |
|---|---|---|---|
| Extension icons (`check.png`, `document-sparkle.png`, `warning.png`) | `src/frontend/ChromeExtension/icons/` | **TODO: confirm source** (files carry Adobe XMP metadata) | **TODO** |
| `icon.png` | `src/frontend/ChromeExtension/` | First prototype; unused | **TODO** |

## 6. Templates and research sources

| Resource | Licence / terms | Used for |
|---|---|---|
| DECO3801/DECO7381 course repository template | UQ course material | Repository structure, issue templates, folder READMEs |
| UK Stroke Association aphasia-friendly guidance (summarised in `design/research.md`) | Publicly available guidance; cited, not reproduced | Basis for the simplification rules in `src/backend/prompts.py` |

## 7. Datasets

No datasets are used to train or run the prototype. Evaluation used public web pages (listed in `tests/output-quality/websites.md`) captured as HTML/screenshots for testing only.

---

AI-assisted code and content are disclosed separately in the team's AI-use declaration and prompt logs.
