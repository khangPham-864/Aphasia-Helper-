# Chrome extension

This folder is the live browser client. It grabs page HTML, posts it to the nginx gateway, and replaces the page body with simplified HTML. It does not import Python.

```text
popup click
  → content.js reads document.body.innerHTML
  → background.js POST http://localhost:8080/simplify
  → nginx → FastAPI POST /simplify
  → content.js replaces document.body.innerHTML
```

## Structure

| File | Role |
| --- | --- |
| `manifest.json` | `host_permissions` for `8080`; `service_worker` `background.js`; `content_scripts` → `content.js` |
| `hello.html` | Simplify trigger |
| `popup.js` | Click only; never fetch |
| `content.js` | Grab / replace `document.body.innerHTML` |
| `background.js` | Only `fetch` to `http://localhost:8080/simplify` |
| `icon.png` | Toolbar icon |

Do not import `.py`. Do not use native messaging. Do not fetch `:8000` or `:8765`.

## Behaviours

### Grab and replace (`content.js`)

On `RUN_SIMPLIFY`, read `document.body.innerHTML`, send it to the background worker, and replace `document.body.innerHTML` with the returned HTML.

Grabbing `document.body.innerHTML` (not the whole outerHTML) keeps `<head>` intact. This still sends the whole body as one blob.

### Fetch (`background.js`)

`background.js` is the only script that talks to the gateway.

```text
POST http://localhost:8080/simplify
```

Do not `fetch` from popup or content script. Do not embed API keys.

### Privacy

Whole-page HTML (`document.body.innerHTML`) is sent to the gateway and the configured LLM provider. That is a third-party network hop, not on-device processing.

Do not send cookies, credentials, or API keys. Do not log page content. Do not store medical profiles, browsing history, or URLs.

## JSON contract

Request:

```json
{
  "text": "<p>Your appointment is at 3pm on Tuesday.</p>"
}
```

Success response:

```json
{
  "simplified": "<p>Your appointment is at 3pm on Tuesday.</p>"
}
```

With `LLM_PROVIDER=mock`, `simplified` equals the input `text`. Extra JSON fields are rejected (`extra="forbid"`).
