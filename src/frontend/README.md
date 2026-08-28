# Frontend

This folder contains the Chrome extension that talks to the public nginx gateway.

- Live path: extension → nginx `:8080/simplify`.
- No DemoProgram. No `/api/v1/transform`.
- `ChromeExtension/` grabs `document.body.innerHTML`, POSTs `{ "text" }` via `background.js`, and replaces the page body with `{ "simplified" }`.

See [ChromeExtension/README.md](ChromeExtension/README.md) for extension structure, behaviours, and JSON examples.

Do not point clients at backend container port `8000` unless you are deliberately bypassing nginx.

Do not embed API keys in frontend or extension code.

## Expected extension data flow

```text
popup click
  → content.js reads document.body.innerHTML
  → background.js POST http://localhost:8080/simplify
  → nginx → FastAPI POST /simplify
  → content.js replaces document.body.innerHTML
```

## Backend contract

- Request: `{ "text": "<html...>" }`
- Response: `{ "simplified": "<html...>" }`
- Public write API: `http://localhost:8080/simplify`
- Extension fetch target: `http://localhost:8080/simplify` from `background.js` only (never `:8000`)
