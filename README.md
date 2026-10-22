# Aphasia Helper

Aphasia Helper makes dense web pages easier to read. People with aphasia can have trouble with language, and the wording of a page is often the barrier. The extension opens as a Chrome or Edge side panel. **Make easy** replaces the current page body with shorter, plainer HTML. **Show original** puts that page back.

Gemini or ChatGPT does the rewrite through a small FastAPI service. The server does not store the page. When **Save pages** is on, the browser keeps a local cache of simplified pages.

The side-panel slider has three levels. The same numbers are the `level` field on `POST /simplify` and the keys in `RULES_BY_LEVEL` (`src/backend/prompts.py`).

| Value | Name | Reading target |
| --- | --- | --- |
| 1 (left) | Simple | Most simplified, about US grade 2–3 |
| 2 (default) | Standard | About US grade 5 |
| 3 (right) | Complex | Least simplified, about US grade 6–8 |

This repository is also the DECO3801 / DECO7381 project record. Specification, design, documentation, evidence, tests, and deployment notes stay in their folders.

## Overall structure

| Piece | Where | Role |
| --- | --- | --- |
| Side panel | `src/frontend/ChromeExtension/` | Manifest V3 extension. Details in [Frontend](./src/frontend/README.md). |
| Public URL | `http://localhost:8080` | Nginx in Docker, or Uvicorn directly in local mode. |
| Gateway | `deployment/nginx.conf` | Host port 8080 → container port 80 → `backend:8000`. |
| API | `src/backend/` | FastAPI: `POST /simplify`, `GET /health`, `GET /`. Details in [Backend](./src/backend/README.md). |
| Models | `src/backend/llm/` | `mock`, `gemini`, and `openai` (alias `gpt`). Prompts in `src/backend/prompts.py`. |

Host port **8000 is not published**. The extension always calls **8080**.

`src/database/` is reserved for the course layout. The running app does not use it.

```text
src/
├── frontend/ChromeExtension/   # side panel, content script, service worker
├── backend/                    # FastAPI, prompts, LLM providers
└── database/                   # reserved; the app does not use it
deployment/nginx.conf
docker-compose.yaml
spec/  design/  docs/  evidence/  tests/
```

## Overall workflow

```text
Make easy, Refresh, or Auto
  → content.js reads the first original document.body.innerHTML
  → background.js
       block list → stop ("blocked")
       IndexedDB cache (unless Refresh) → apply saved HTML
       size limit 250,000 characters (unless Allow big pages) → stop ("too_large")
       POST http://localhost:8080/simplify
         { "text", "level": 1|2|3, "provider": "gemini"|"openai" }
  → Docker: Nginx → FastAPI on container port 8000
    Local: FastAPI on port 8080 directly
  → the request "provider" selects Gemini or ChatGPT
    ("mock" only when the JSON says "provider": "mock")
  → { "simplified": "<html>" }
  → background.js stores the result when Save pages is On
  → content.js replaces document.body.innerHTML
```

Extension messages, cache, and the block list are in [src/frontend/README.md](./src/frontend/README.md). Providers, ports, and error codes are in [src/backend/README.md](./src/backend/README.md).

## Architecture

The C4 container diagram shows the parts that run separately and how they connect. The extension runs in Chrome or Edge, the nginx gateway and FastAPI backend run in Docker, and Gemini or OpenAI does the rewrite.

![C4 container diagram of Aphasia Helper](./design/C4SystemDiagram.png)

The same flow at the level of the code files:

![System diagram of Aphasia Helper showing the side panel, content script, background script, cache, nginx, FastAPI and the LLM API](./design/SystemDiagram_v2.png)

| Diagram box | Code |
| --- | --- |
| Side panel | `src/frontend/ChromeExtension/hello.html`, `popup.js` |
| Content script | `src/frontend/ChromeExtension/content.js` |
| Background worker and local page cache | `src/frontend/ChromeExtension/background.js` |
| Gateway (nginx) | `deployment/nginx.conf`, `docker-compose.yaml` |
| Backend (FastAPI) | `src/backend/` |
| Gemini / OpenAI | `src/backend/llm/gemini.py`, `src/backend/llm/openai.py` |

The first sketch of the design, from the September prototype, is in [`design/sketchedSystemDiagram.png`](./design/sketchedSystemDiagram.png). The reasons behind the architecture are in the [decision log](./docs/decisions/decision-log.md).

## README Index

### Project overview

* [Main project README](./README.md)
* [Source code overview](./src/README.md)

### Project documentation

* [Documentation overview](./docs/README.md)
* [Architecture decisions](./docs/decisions/README.md) and [decision log](./docs/decisions/decision-log.md)
* [Project risks](./docs/risks/README.md) and [risk register](./docs/risks/risk-register.md)
* [AI use declaration](./AI-USE-DECLARATION.md)
* [External resources](./docs/external-resources/README.md)

### Implementation

* [Backend](./src/backend/README.md)
* [Frontend](./src/frontend/README.md)

---

# Run and Test the Aphasia Helper Extension

The extension can use either of these runtime modes:

| Mode | Public URL used by the extension | Request path |
| --- | --- | --- |
| **Docker** | `http://localhost:8080/simplify` | Extension → Nginx → FastAPI |
| **Local Python** | `http://localhost:8080/simplify` | Extension → FastAPI directly |

> **Choose one mode at a time.** Both modes use host port `8080`, so Docker and
> local Uvicorn cannot listen on that port at the same time.

The extension always sends `provider`: `gemini` by default, or `openai` when **ChatGPT** is chosen in Settings. A request that omits `provider` also uses Gemini. It does not use the server `LLM_PROVIDER` value (`mock` unless `.env` says otherwise). To see a rewritten page in the browser, put the matching key (`GEMINI_API_KEY` or `OPENAI_API_KEY`) in `.env`: the repository-root `.env` for Docker (`env_file` in `docker-compose.yaml`), or `src/backend/.env` for local Python. Without that key the side panel shows `Cannot make words easier. Try later.` The `mock` provider returns the HTML unchanged and needs no key. It runs only when the JSON says `"provider": "mock"`.

---

# Option A — Run with Docker and Nginx

Use this mode to test the complete deployed request path:

~~~text
Chrome or Edge extension
  -> http://localhost:8080/simplify
  -> Nginx gateway on container port 80
  -> FastAPI backend on container port 8000
~~~

Host port `8000` is not published in this mode.

## A1. Open a terminal in the repository root

The terminal must be in the folder containing `docker-compose.yaml`.

## A2. Start the backend and Nginx gateway

~~~powershell
docker compose up --build
~~~

Leave this terminal open. The public API entry is:

~~~text
http://localhost:8080
~~~

The extension sends `gemini` unless Settings chooses ChatGPT. A curl call can send `"provider": "mock"` with no API key.

## A3. Verify the gateway

Open a second terminal and run:

~~~powershell
curl.exe http://localhost:8080/health
~~~

Expected result:

- HTTP status `200`
- A JSON body containing `"status": "ok"`

If this health request fails, fix the Docker or gateway problem before testing
the extension.

## A4. Load the extension

The Manifest V3 extension works in both Microsoft Edge and Google Chrome.

1. Open `edge://extensions` or `chrome://extensions`.
2. Turn on **Developer mode**.
3. Click **Load unpacked**.
4. Select:

   ~~~text
   .\src\frontend\ChromeExtension
   ~~~

5. Pin **Aphasia Helper** so its icon is easy to access.

If the extension is already loaded, use the extension page's **Reload** button
after changing extension code.

## A5. Test on Australia Post (or any web page)

1. Open [Australia Post](https://auspost.com.au).
2. Refresh the page once after loading or reloading the extension. This allows
   `content.js` to be injected.
3. Click the **Aphasia Helper** extension icon. This opens the side panel.
4. Click **Make easy** in the side panel.
5. Look at the website page, not only the side panel. The panel shows
   `Processing...` and then `DONE!`.

The request flow is:

~~~text
Click Make easy
  -> content.js reads document.body.innerHTML
  -> background.js checks the block list, its page cache, and the size limit
  -> background.js sends POST http://localhost:8080/simplify
     { "text", "level", "provider" }
  -> Nginx forwards the request to backend:8000
  -> FastAPI calls Gemini or OpenAI and returns { "simplified": "<html>" }
  -> background.js saves the result in its page cache when Save pages is On
  -> content.js replaces document.body.innerHTML
~~~

A page that was already simplified at the same level is served from the
extension's cache without calling the backend. Use the **Refresh** button
(circular arrow, next to **Show original**) to force a fresh call. Turning
**Save pages** Off deletes the saved pages. Changing the AI model does the same.

## A6. Stop Docker

Press `Ctrl+C` in the terminal running Compose.

If you plan to switch to local mode, make sure the Compose services have
released port `8080`:

~~~powershell
docker compose down
~~~

---

# Option B — Run FastAPI Locally Without Docker

Use this mode for direct backend development:

~~~text
Chrome or Edge extension
  -> http://localhost:8080/simplify
  -> local FastAPI/Uvicorn process
~~~

In this mode:

- Nginx is not running.
- Docker is not required for the request.
- Uvicorn listens directly on host port `8080`.
- The extension URL does not need to change.

## B1. Make sure Docker is not using port 8080

If Compose is still running, stop it from the repository root:

~~~powershell
docker compose down
~~~

You cannot start local Uvicorn on `8080` while the gateway is already using that
port.

## B2. Open a terminal in the repository root


## B3. Enter the backend folder

This step is required so the backend imports and `src/backend/.env` loading work
as expected:

~~~powershell
cd src\backend
~~~

## B4. Install the Python packages

~~~powershell
pip install -r requirements.txt
~~~

`"provider": "mock"` does not need a `.env` file. The extension asks for
Gemini or OpenAI, so add the matching API key to `src/backend/.env` before
testing in the browser.

## B5. Start FastAPI directly on port 8080

~~~powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8080 --reload
~~~

Leave this terminal open. You should see output similar to:

~~~text
Uvicorn running on http://127.0.0.1:8080
~~~

Port `8080` replaces the Nginx public entry in this local mode. Do not start
Uvicorn on `8000` for extension testing unless you also change the extension
URL.

## B6. Verify the local API

Open a second terminal and run:

~~~powershell
curl.exe http://localhost:8080/health
~~~

Expected result:

- HTTP status `200`
- A JSON body containing `"status": "ok"`

## B7. Load the extension

1. Open `edge://extensions` or `chrome://extensions`.
2. Turn on **Developer mode**.
3. Click **Load unpacked**.
4. Select:

   ~~~text
   .\src\frontend\ChromeExtension
   ~~~

5. Pin **Aphasia Helper**.

If it is already loaded, reload it from the extensions page after changing its
code.

## B8. Test on Australia Post (or any webpage)

1. Open [Australia Post](https://auspost.com.au).
2. Refresh the website once so `content.js` is injected.
3. Click the extension icon to open the side panel.
4. Click **Make easy**.
5. Check the website page for the result.

The local request flow is:

~~~text
Click Make easy
  -> content.js reads document.body.innerHTML
  -> background.js checks the block list, its page cache, and the size limit
  -> background.js sends POST http://localhost:8080/simplify
     { "text", "level", "provider" }
  -> local FastAPI handles the request directly
  -> background.js saves the result in its page cache when Save pages is On
  -> content.js replaces document.body.innerHTML
~~~

The extension sends `provider: "gemini"` (or `openai`), so `src/backend/.env`
needs the matching API key even in local mode.

## B9. Stop the local server

Press `Ctrl+C` in the terminal running Uvicorn.

---

# Troubleshooting

| Symptom | Likely cause | What to check |
| --- | --- | --- |
| Uvicorn reports that port 8080 is already in use | The Docker gateway or another process is already using port 8080 | Stop Compose before using local mode |
| Docker cannot publish port 8080 | Local Uvicorn or another process is already using port 8080 | Stop the local process before starting Compose |
| `/health` does not respond in Docker mode | Backend or Nginx is not ready | Check `docker compose ps` and container logs |
| `/health` does not respond in local mode | Uvicorn is not running or started from the wrong folder | Start it from `src\backend` on port 8080 |
| Side panel says `Cannot connect. Try later.` | Nothing is listening on port 8080, or nginx cannot reach the backend (502) | Check `/health` |
| Side panel says `Cannot read this page. Open another page.` | The content script is not in this tab: a browser page (`edge://`, `chrome://`, Web Store), or a tab opened before the extension was loaded | Refresh the website, or test on `https://auspost.com.au` |
| Side panel says `Cannot make words easier. Try later.` | The backend failed: usually the API key for the selected AI model is missing, or the provider timed out | Check the backend logs and the `.env` file |
| Side panel says `This app cannot be made easy. Try a normal web page.` | The site is on the extension's block list (Gmail, Google Docs, Teams, etc.) | Expected; use a normal web page |
| Side panel says `This page is too big. You can allow big pages in Settings.` | The page body is over 250,000 characters | Turn on **Allow big pages** in Settings |
| The page shows an old simplified version | It was served from the extension's page cache (kept 14 days while Save pages is On) | Click **Refresh** for this page. Turning **Save pages** Off deletes the saved pages. Changing the AI model does the same. |
| Extension changes are not appearing | The unpacked extension or website was not reloaded | Reload the extension, then refresh the website |

---

# Quick verification checklist

## Docker mode

- [ ] Docker Desktop is running.
- [ ] The terminal is in the repository root.
- [ ] `docker compose up --build` is running.
- [ ] `http://localhost:8080/health` returns HTTP 200.
- [ ] The extension was loaded or reloaded.
- [ ] The root `.env` has the API key for the AI model selected in Settings (Gemini by default).
- [ ] Australia Post was refreshed after loading the extension.
- [ ] **Make easy** was clicked in the side panel.
- [ ] The result was checked on the webpage.

## Local mode

- [ ] Docker is not using port 8080.
- [ ] The terminal was changed to `src\backend`.
- [ ] Python dependencies were installed.
- [ ] Uvicorn is running on `127.0.0.1:8080`.
- [ ] `http://localhost:8080/health` returns HTTP 200.
- [ ] The extension was loaded or reloaded.
- [ ] `src/backend/.env` has the API key for the AI model selected in Settings (Gemini by default).
- [ ] Australia Post was refreshed after loading the extension.
- [ ] **Make easy** was clicked in the side panel.
- [ ] The result was checked on the webpage.
