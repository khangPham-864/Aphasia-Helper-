# Frontend

This folder contains the Aphasia Helper browser extension (Chrome / Edge, Manifest V3). It opens as a side panel and talks to the public nginx gateway.

- Live path: extension → nginx `:8080/simplify`.
- No DemoProgram. No `/api/v1/transform`.
- `ChromeExtension/` grabs `document.body.innerHTML`, POSTs `{ "text", "level", "provider" }` via `background.js`, and replaces the page body with `{ "simplified" }`.
- Simplified pages are cached in IndexedDB by the service worker, so revisiting a page does not call the backend again.

See [ChromeExtension/README.md](ChromeExtension/README.md) for extension structure, messages, behaviours, cache, and JSON examples. See the [root README](../../README.md) for how to run the backend and load the extension.

Do not point clients at backend container port `8000` unless you are deliberately bypassing nginx.

Do not embed API keys in frontend or extension code.

## User-facing features

| Control | Where | Stored as |
| --- | --- | --- |
| `Make easy` / `Show original` / `Try again` | Side panel | — |
| `Refresh` (re-simplify, skip cache) | Side panel, after a page is simplified | — |
| Level slider (least ↔ most simplified) | Side panel | `simplifyLevel` (1–3, default 2) |
| `Auto` (simplify pages as they load) | Side panel | `autoSimplify` (default Off) |
| `Save pages` (cache results) | Side panel | `cachePages` (default On) |
| `AI Model` (Gemini or ChatGPT) | Settings | `llmProvider` (default `gemini`) |
| `Allow big pages` (over 250,000 chars) | Settings | `allowLargePages` (default Off) |

## Expected extension data flow

```text
side panel click (or Auto-Simplify)
  → content.js reads document.body.innerHTML
  → background.js: block list → cache → size limit
  → background.js POST http://localhost:8080/simplify
  → nginx → FastAPI POST /simplify → Gemini or OpenAI
  → background.js caches the result
  → content.js replaces document.body.innerHTML
```

## Backend contract

- Request: `{ "text": "<html...>", "level": 1|2|3, "provider": "gemini"|"openai" }`
- Response: `{ "simplified": "<html...>" }`
- Public write API: `http://localhost:8080/simplify`
- Extension fetch target: `http://localhost:8080/simplify` from `background.js` only (never `:8000`)
- The `provider` sent by the extension overrides the server's `LLM_PROVIDER`, so the backend needs the matching API key (`GEMINI_API_KEY` or `OPENAI_API_KEY`) for the extension to work.

## Tests

`tests/frontend/` is still empty; there are no automated extension tests yet.
