# DECO3801 / DECO7381 Team Project Repository

This repository is the working space for your DECO3801 / DECO7381 team project.

Your team should use this repository to store your prototype code, design artefacts, documentation, project evidence, testing materials, deployment notes, and other relevant project work.

This repository is also part of your project evidence. Teaching staff will use it to review team progress, project quality, decision-making, and individual contributions throughout the semester.

Teams must keep the major folders for specification, design, documentation, evidence, source code, testing, and deployment. Teams may adapt the internal source-code structure to suit their project architecture.

---

## Repository Structure

```text
project/
├── deployment/
│   └── README.md
├── design/
│   └── README.md
├── docs/
│   ├── meeting-notes/
│   ├── decisions/
│   └── risks/
├── evidence/
│   ├── weekly-contribution/
│   ├── user-testing/
│   └── screenshots/
├── spec/
│   ├── requirements.md
│   ├── statement-of-work.md
│   └── user-stories.md
├── src/
│   ├── frontend/
│   ├── backend/
│   └── database/
│       ├── schema/
│       ├── migrations/
│       └── seed-data/
└── tests/
    ├── frontend/
    ├── backend/
    └── integration/
```

---

## Getting Started

This repository has already been created for your team, with all team members and teaching staff added.

Use this repository for all of your team's project work. Update this `README.md` to match your project, and start using issues, branches, commits, pull requests, and GitHub Projects from the beginning of the semester.

Your repository is part of your project evidence. It should show regular progress, not only final submission files.

---

## README Index
### Project Overview
* [Main Project README](./README.md)
* [Source Code Overview](./src/README.md)
### Project Documentation
* [Documentation Overview](./docs/README.md)
* [Architecture Decisions](./docs/decisions/README.md)
* [Project Risks](./docs/risks/README.md)
* [External Resources](./docs/external-resources/README.md)
### Backend
* [Backend Documentation](./src/backend/README.md)
### Frontend
* [Frontend Documentation](./src/frontend/README.md)
* [Chrome Extension Documentation](./src/frontend/ChromeExtension/README.md)

---

# Run and Test the Aphasia Helper Extension

The extension can use either of these runtime modes:

| Mode | Public URL used by the extension | Request path |
| --- | --- | --- |
| **Docker** | `http://localhost:8080/simplify` | Extension → Nginx → FastAPI |
| **Local Python** | `http://localhost:8080/simplify` | Extension → FastAPI directly |

> **Choose one mode at a time.** Both modes use host port `8080`, so Docker and
> local Uvicorn cannot listen on that port at the same time.

The server's default `LLM_PROVIDER` is `mock`, but the extension always sends
its own `provider` (`gemini` by default, or `openai` if **ChatGPT** is chosen in
the side panel's Settings), and that overrides the server setting. To see a real
result in the browser, put the matching key (`GEMINI_API_KEY` or
`OPENAI_API_KEY`) in `.env` — the repository root `.env` for Docker
(`env_file` in `docker-compose.yaml`), or `src/backend/.env` for local Python.
Without it the side panel shows
`Cannot make words easier. Try later.` The `mock` provider (returns the HTML
unchanged, no key needed) is only reachable with curl by sending
`"provider": "mock"`.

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

The provider defaults to `mock` when `LLM_PROVIDER` is not set.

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
  -> background.js saves the result in its page cache
  -> content.js replaces document.body.innerHTML
~~~

A page that was already simplified at the same level is served from the
extension's cache without calling the backend. Use the **Refresh** button
(circular arrow, next to **Show original**) to force a fresh call.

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

The server's default `mock` provider does not need a `.env` file, but the
extension asks for Gemini or OpenAI, so add the matching API key to
`src/backend/.env` before testing in the browser.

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
  -> background.js sends POST http://localhost:8080/simplify
  -> local FastAPI handles the request directly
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
| Side panel says `This app cannot be made easy.` | The site is on the extension's block list (Gmail, Google Docs, Teams, etc.) | Expected; use a normal web page |
| Side panel says `This page is too big.` | The page body is over 250,000 characters | Turn on **Allow big pages** in Settings |
| The page shows an old simplified version | It was served from the extension's page cache (kept 14 days) | Click **Refresh**, or turn off **Save pages** |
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
