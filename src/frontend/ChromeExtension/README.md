# Chrome extension

This folder is the live browser client. It grabs page HTML, posts it to the nginx gateway, and replaces the page body with simplified HTML. It does not import Python.

```text
popup click or Auto-Simplify on a new / uncached page
  → content.js reads the original document.body.innerHTML
  → background.js POST http://localhost:8080/simplify
  → nginx → FastAPI POST /simplify
  → content.js caches that href (memory only) and replaces document.body.innerHTML
```

## Structure

| File | Role |
| --- | --- |
| `manifest.json` | `host_permissions` for `8080`; `service_worker` `background.js`; `content_scripts` → `content.js`; `storage` for prefs; `webNavigation` for same-document URL changes |
| `hello.html` | Popup shell (`default_popup`) |
| `popup.css` | Popup layout |
| `popup.js` | Status UI + click; never fetch |
| `content.js` | Grab / replace `document.body.innerHTML`; Auto-Simplify on load and on same-document navigation; in-memory href cache |
| `background.js` | `fetch` to `http://localhost:8080/simplify`; `PAGE_CHANGED` on `onHistoryStateUpdated` |
| `icons/document-sparkle.png` | Static toolbar icon |

Do not import `.py`. Do not use native messaging. Do not fetch `:8000` or `:8765`.

## Behaviours

### Popup (`hello.html` / `popup.js`)

The popup is status UI and click only. It never `fetch`es the gateway.

One primary button:

- Ready / Error: `Make easy` / `Try again` → `{ type: "RUN_SIMPLIFY" }`
- Completed: `Show original` → `{ type: "RESTORE_ORIGINAL" }`

Status text: `Ready` → `Processing...` → `DONE!`, or the error sentence on failure. Status icons stay in `#iconArea`. The toolbar icon does not change.

### Simplification level

Three ticks on `#levelSlider`. Left (`1`) is least simplify. Right (`3`) is most simplify. Default is `2`.

The saved tick is `simplifyLevel` in `chrome.storage.local`. Until `/simplify` accepts a level field, every tick still posts the same `{ "text" }` body. Re-simplify always sends the stashed original HTML, not already-simplified HTML.

### Auto-Simplify

`Auto-Simplify` is a boolean `autoSimplify` in `chrome.storage.local`. Default is Off.

- Off: simplify only from the popup button.
- On: `content.js` runs the existing simplify work when a supported page loads, and again on same-document URL changes (`PAGE_CHANGED`, `popstate`, `hashchange`) after a short wait for the new DOM. Turning On also sends one `RUN_SIMPLIFY` for the current tab. Changing the slider while On, on an already simplified tab, re-runs from the original.
- A successful simplify is stored in a tab-document `Map` keyed by href + level (not `chrome.storage.local`). Auto Back / Forward to that href, at the same level, reapplies the cached HTML and does not POST `/simplify`.
- Turning Off does not rewrite the current page.
- `Show original` restores the current tab, deletes that href from the cache (Auto On or Off), and does not write `autoSimplify`. Auto visit to that href afterwards is a new simplify.

Skip `chrome:`, `edge:`, `about:`, and `moz-extension:` pages. Do not loop on an already simplified body. Do not apply a stale `/simplify` response after the URL has changed.

### Grab and replace (`content.js`)

On `RUN_SIMPLIFY` or auto-run, send the first original `document.body.innerHTML` to the background worker, and replace `document.body.innerHTML` with the returned HTML only on success.

Grabbing `document.body.innerHTML` (not the whole outerHTML) keeps `<head>` intact. This still sends the whole body as one blob.

### Fetch (`background.js`)

`background.js` is the only script that talks to the gateway.

```text
POST http://localhost:8080/simplify
```

Do not `fetch` from popup or content script. Do not embed API keys.

### Privacy

Whole-page HTML (`document.body.innerHTML`) is sent to the gateway and the configured LLM provider. That is a third-party network hop, not on-device processing.

Do not send cookies, credentials, or API keys. Do not log page content. Do not store medical profiles, browsing history, or URLs. `chrome.storage.local` holds only `autoSimplify` and `simplifyLevel`. Simplified HTML for Back/Forward reuse stays in `content.js` memory for the current document only.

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
