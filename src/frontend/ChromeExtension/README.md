# Chrome extension

This folder is the live browser client. It grabs page HTML, posts it to the nginx gateway, and replaces the page body with simplified HTML. It does not import Python.

```text
popup click or Auto-Simplify
  → content.js reads the original document.body.innerHTML
  → background.js checks its IndexedDB cache
      hit  → skip straight to the last step
      miss → POST http://localhost:8080/simplify
             JSON { "text": html, "level": 1|2|3 }
             → nginx → FastAPI POST /simplify
             → background.js saves the result to IndexedDB
  → content.js replaces document.body.innerHTML with it, unmodified
```

## Structure

| File | Role |
| --- | --- |
| `manifest.json` | `host_permissions` for `8080`; `service_worker` `background.js`; `content_scripts` → `content.js`; `storage` for prefs; `unlimitedStorage` for the page cache; `webNavigation` for same-document URL changes |
| `hello.html` | Popup shell (`default_popup`) |
| `popup.css` | Popup layout |
| `popup.js` | Status UI + click; never fetch |
| `content.js` | Grab / replace `document.body.innerHTML`; Auto-Simplify on load and on same-document navigation |
| `background.js` | `fetch` to `http://localhost:8080/simplify`; IndexedDB page cache; `PAGE_CHANGED` on `onHistoryStateUpdated` |
| `icons/document-sparkle.png` | Static toolbar icon |

Do not import `.py`. Do not use native messaging. Do not fetch `:8000` or `:8765`.

## Behaviours

### Popup (`hello.html` / `popup.js`)

The popup is status UI and click only. It never `fetch`es the gateway.

One primary button:

- Ready / Error: `Make easy` / `Try again` → `{ type: "RUN_SIMPLIFY" }`
- Completed: `Show original` → `{ type: "RESTORE_ORIGINAL" }`

A second, icon-only `Refresh` button (a circular arrow) appears next to the primary button only in the Completed state → `{ type: "REFRESH_SIMPLIFY" }`. It re-simplifies the current page skipping any saved copy, then overwrites that saved copy with the fresh result. Use it when a page has changed and the cached version is out of date.

Status text: `Ready` → `Processing...` → `DONE!`, or one of five failure sentences. Status icons stay in `#iconArea`. The toolbar icon does not change. The button stays `Try again` for every failure.

| Sentence | When |
| --- | --- |
| `Cannot connect. Try later.` | `fetch` threw (`status` 0), or nginx returned **502** because the backend is down |
| `Cannot make words easier. Try later.` | The backend answered **503**, **504**, **500**, or a rare **400** / **422** |
| `Cannot read this page. Open another page.` | No tab, or no content script (`chrome:`, `edge:`, and other blocked pages) |
| `This app cannot be made easy. Try a normal web page.` | The URL is on `BLOCKED_SITES` (`status` `"blocked"`) |
| `This page is too big. You can allow big pages in Settings.` | The body HTML is over `MAX_PAGE_CHARS` and `Allow big pages` is Off (`status` `"too_large"`) |

`busy` and `stale` stay on `Processing...`. Opening the panel on a blocked page stays `Ready` until `Make easy`. A real failure is remembered on that tab (`lastFail` plus `lastFailStatus`) until success, `Show original`, or a page change, so reopening the panel shows the same sentence.

### Simplification level

Three ticks on `#levelSlider`. Left (`1`) is least simplify. Right (`3`) is most simplify. Default is `2`.

The saved tick is `simplifyLevel` in `chrome.storage.local`. The POST body includes `level` `1` | `2` | `3`. Backend `HTML_RULES_1` / `_2` / `_3` match least / medium / most. Re-simplify always sends the stashed original HTML, not already-simplified HTML.

### Auto-Simplify

`Auto-Simplify` is a boolean `autoSimplify` in `chrome.storage.local`. Default is Off.

- Off: simplify only from the popup button.
- On: `content.js` runs the existing simplify work when a supported page loads, and again on same-document URL changes (`PAGE_CHANGED`, `popstate`, `hashchange`) after a short wait for the new DOM. Turning On also sends one `RUN_SIMPLIFY` for the current tab. Changing the slider while On, on an already simplified tab, re-runs from the original.
- Before an automatic run actually fires, `content.js` waits `AUTO_DWELL_MS` (1.5s). A full-page navigation away — clicking a search result, following a link — tears down the content script before that wait is up, so a page only glanced at is never sent for simplification. Backgrounding the tab, or a same-document route change, during the wait also cancels it.
- A successful simplify — manual, automatic, or `Refresh` — is saved by `background.js` to IndexedDB, keyed by href + level, whenever `Save pages` is On. Returning to that href at the same level reapplies the saved HTML and does not POST `/simplify`, whether reached by Back / Forward, a fresh navigation, or a later browser session. This no longer depends on Auto being On — Auto only controls whether a page is simplified *automatically*.
- Turning Off does not rewrite the current page.
- `Show original` restores the current tab and does not write `autoSimplify`. It does **not** touch the cache — a later visit to that href still reapplies the saved HTML instantly, on the reasoning that restoring is "show me the original for now", not "this result was wrong". Saved pages are only removed by expiry, the 100-entry cap, or `Refresh` overwriting them.

Skip `chrome:`, `edge:`, `about:`, and `moz-extension:` pages. Do not loop on an already simplified body. Do not apply a stale `/simplify` response after the URL has changed.

### Cache (`background.js`)

Simplified pages are saved to IndexedDB, opened from the service worker.

This has to be the service worker. A content script's `indexedDB` belongs to
the **host page's** origin, so a cache opened in `content.js` would be written
into each website's own database, split per site and readable by that site's
own scripts. Opened from `background.js` it belongs to `chrome-extension://<id>`.

| | |
| --- | --- |
| Store | `aphasia-cache` → `pages` |
| Key | `[href, level]` (fragment stripped; `http`/`https` only) |
| Index | `bySavedAt` — used for eviction and expiry |
| Limit | 100 entries (~31 KB each, so ~3 MB) |
| Expiry | 24 hours, swept on service worker startup |
| Runs when | `cachePages` is On — applies to manual clicks, `Refresh`, and automatic runs alike |
| Off switch | `cachePages` in `chrome.storage.local`; off stops reads and writes but keeps saved pages (turning it back On makes them available again) |
| Provider | Not part of the key — entries are shared across AI models, and switching model does not clear the cache |
| Bypass | `Refresh` sets `force: true` on the request; `background.js` skips the read but still writes the fresh result back |

### Grab and replace (`content.js`)

On `RUN_SIMPLIFY` or auto-run, send the first original `document.body.innerHTML` to the background worker, and replace `document.body.innerHTML` with the returned HTML only on success.

Grabbing `document.body.innerHTML` (not the whole outerHTML) keeps `<head>` intact. This still sends the whole body as one blob.

### Block list (`background.js`)

`BLOCKED_SITES` lists web apps that rebuild their page with script: Gmail, Google Docs / Drive / Calendar / Maps, Outlook, Teams, Office, WhatsApp, Slack, Discord channels, Notion, Figma and Canva editors, and similar. Replacing their body breaks the app and the HTML is mostly UI, so a request is wasted tokens.

- An entry's `host` matches that host and any subdomain. An entry with `paths` blocks only URLs whose path starts with one of them (e.g. `google.com` + `/maps`).
- The check runs first in `handleSimplify`, before the cache and the size limit, so nothing is read, written or sent. The worker returns `{ "simplified": null, "status": "blocked" }`.
- There is no override. Auto-Simplify hits the same check, so opening the panel on a blocked page with Auto On shows the message.

### Page size limit (`background.js`)

Before calling the backend, `background.js` checks the length of the body HTML against `MAX_PAGE_CHARS` (250,000 characters). Anything larger, such as a long Wikipedia article, is not sent, and the worker returns `{ "simplified": null, "status": "too_large" }`. This saves tokens on pages that are slow and likely to fail anyway. The test pages in `tests/evidence` are all under ~140 KB.

- The check runs **after** the cache lookup, so a big page saved earlier is still served from the cache.
- `Allow big pages` in Settings (`allowLargePages` in `chrome.storage.local`, default Off) skips the check.
- Auto-Simplify hits the same check, so a big page fails with the same message without any request.

### Fetch (`background.js`)

`background.js` is the only script that talks to the gateway.

```text
POST http://localhost:8080/simplify
body: { "text": html, "level": 1|2|3 }
```

Still one URL. Do not `fetch` from popup or content script. Do not embed API keys. Do not read the backend `detail` text.

On failure the worker returns `{ "simplified": null, "status": <code> }` instead of throwing the status away. `0` means `fetch` threw. A 200 body with no `simplified` string is returned as `status` 500. Success has no `status`.

### Privacy

Whole-page HTML (`document.body.innerHTML`) is sent to the gateway and the configured LLM provider. That is a third-party network hop, not on-device processing.

Do not send cookies, credentials, or API keys. Do not log page content. Do not store medical profiles.

`chrome.storage.local` holds only `autoSimplify`, `simplifyLevel`, `cachePages`, `allowLargePages`, and `llmProvider`.

The page cache does store page URLs and simplified page content, on the user's own disk, under the extension's origin (`chrome-extension://<id>`). No website can read it and none of it is sent anywhere. It is **not** encrypted at rest, so anyone with access to the browser profile directory can read it. Entries expire after 24 hours, the store is capped at 100 pages, and `Save pages` in the popup turns caching off (saved pages are kept until they expire, but are not read or written while it is off).

## JSON contract

Request:

```json
{
  "text": "<p>Your appointment is at 3pm on Tuesday.</p>",
  "level": 2
}
```

Omitted `level` defaults to `2` on the server.

Success response:

```json
{
  "simplified": "<p>Your appointment is at 3pm on Tuesday.</p>"
}
```

With `LLM_PROVIDER=mock`, `simplified` equals the input `text`. Extra JSON fields are rejected (`extra="forbid"`).
