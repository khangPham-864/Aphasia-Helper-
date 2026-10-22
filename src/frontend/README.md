# Frontend

This folder is the Aphasia Helper browser extension (Chrome and Edge, Manifest V3). It opens as a side panel, sends the page body to `http://localhost:8080/simplify`, and replaces that body with the HTML that comes back. It does not import Python.

How to start the backend and load the extension is in the [root README](../../README.md). API, providers, and error codes are in the [backend README](../backend/README.md).

The panel never calls the network. `background.js` is the only script that `fetch`es the gateway. Do not call port `8000` or `8765`. Do not put API keys in the extension.

`tests/frontend/` has no automated extension tests yet.

```text
side panel "Make easy", Refresh, or Auto-Simplify
  → content.js reads the original document.body.innerHTML
  → background.js checks BLOCKED_SITES        (blocked → stop, "blocked")
  → background.js checks its IndexedDB cache
      hit  → skip straight to the last step
      miss → check MAX_PAGE_CHARS             (too big → stop, "too_large")
           → POST http://localhost:8080/simplify
             JSON { "text": html, "level": 1|2|3, "provider": "gemini"|"openai" }
             → nginx or local Uvicorn → FastAPI POST /simplify
           → background.js saves the result to IndexedDB when Save pages is On
  → content.js replaces document.body.innerHTML with it, unmodified
```

## Structure

| File | Role |
| --- | --- |
| `ChromeExtension/manifest.json` | `side_panel.default_path` → `hello.html`; `host_permissions` for `localhost:8080` and `127.0.0.1:8080`; service worker `background.js`; `content_scripts` → `content.js` on `<all_urls>`; permissions `sidePanel`, `activeTab`, `scripting`, `storage`, `unlimitedStorage`, `webNavigation`; `icons/*` as `web_accessible_resources` |
| `ChromeExtension/hello.html` | Side panel markup: main view, Settings, and the token modals |
| `ChromeExtension/popup.css` | Side panel layout |
| `ChromeExtension/popup.js` | Status, buttons, and prefs. Never `fetch`es |
| `ChromeExtension/content.js` | Grab and replace `document.body.innerHTML`. Auto-Simplify on load, same-document navigation, and back-forward cache restore |
| `ChromeExtension/background.js` | `fetch` to `http://localhost:8080/simplify`. Block list, size limit, IndexedDB cache. Opens the side panel on toolbar click. Sends `PAGE_CHANGED` on `onHistoryStateUpdated` |
| `ChromeExtension/icons/document-sparkle.png` | Toolbar icon and the Ready icon |
| `ChromeExtension/icons/check.png`, `icons/warning.png` | Done and error icons |
| `ChromeExtension/icon.png` | Unused file from the first prototype |

The files are still named `popup.*` from when the UI was a popup. `background.js` calls `chrome.sidePanel.setPanelBehavior({ openPanelOnActionClick: true })`, so the toolbar icon opens the panel and the panel stays open across tab switches and navigations.

## User-facing controls

| Control | Where | Stored as |
| --- | --- | --- |
| `Make easy` / `Show original` / `Try again` | Side panel | — |
| `Refresh` (re-simplify, skip cache) | Side panel, after a page is simplified | — |
| Level slider | Side panel | `simplifyLevel` (`1`–`3`, default `2`) |
| `Auto` | Side panel | `autoSimplify` (default Off) |
| `Save pages` | Side panel | `cachePages` (default On) |
| `AI Model` (Gemini or ChatGPT) | Settings | `llmProvider` (default `gemini`) |
| `Allow big pages` | Settings | `allowLargePages` (default Off) |
| API token balance and mock checkout | Settings | `userTokens` (default `5`) |

## Messages

| Message | From → to | Purpose |
| --- | --- | --- |
| `RUN_SIMPLIFY` | panel → content | Simplify the current tab (cache-aware) |
| `REFRESH_SIMPLIFY` | panel → content | Simplify again, skipping the cache read (`force: true`) |
| `RESTORE_ORIGINAL` | panel → content | Put the original body back |
| `GET_STATUS` | panel → content | Returns `{ ok, processing, retrying, failed, failStatus, simplified, canRestore }` |
| `STATUS_CHANGED` | content → panel | Re-read status after a state change |
| `PAGE_CHANGED` | background → content | `history.pushState` / `replaceState` happened |
| `SIMPLIFY_TEXT` | content → background | `{ text, url, level, force, provider }` → `{ simplified, cached }` or `{ simplified: null, status }` |
| `CACHE_PEEK` | content → background | `{ url, level }` → `{ hit }`. Read-only. Used by Auto-Simplify |
| `CACHE_DELETE` | → background | Remove every level for one href. No caller in the UI |
| `CACHE_CLEAR` | panel → background | Empty the cache. Sent when **Save pages** is turned Off, and when the AI model changes |

## Side panel

The panel is status and controls. It does not `fetch`.

**Main view**

- Status icon, title `Aphasia Helper`, and status text.
- Level slider (see [Simplification level](#simplification-level)).
- `Auto` toggle (`autoSimplify`).
- `Save pages` toggle (`cachePages`, default On).
- One primary button:
  - Ready or error: `Make easy` / `Try again` → `{ type: "RUN_SIMPLIFY" }`
  - Completed: `Show original` → `{ type: "RESTORE_ORIGINAL" }`
- An icon-only `Refresh` button appears next to the primary button only in the Completed state → `{ type: "REFRESH_SIMPLIFY" }`. It re-simplifies the current page, skips the saved copy, and overwrites that copy with the new result.
- `Pin Aphasia Helper for easier access` when `chrome.action.getUserSettings()` reports the icon is not on the toolbar.

While Processing, the slider, `Auto`, and `Save pages` are disabled.

**Settings** (gear, top left; back arrow returns)

- `API Tokens` shows `userTokens`. **+ Add** opens a local mock checkout (100 tokens for $5.00, or 500 for $20.00). **Pay Now** waits, then adds those tokens in `chrome.storage.local`. No card data is collected, and nothing is sent to a payment service. The balance is not checked before **Make easy**.
- `AI Model` → `llmProvider`: `gemini` (default) or `openai`. Sent as `provider` on every request. Changing it also sends `CACHE_CLEAR`.
- `Allow big pages` → `allowLargePages` (default Off). See [Page size limit](#page-size-limit).

**Status**

Status text moves `Ready` → `Processing...` → `DONE!`, or one of five failure sentences. Icons stay in `#iconArea`. The toolbar icon does not change. The button stays `Try again` for every failure.

| Sentence | When |
| --- | --- |
| `Cannot connect. Try later.` | `fetch` threw (`status` 0), or nginx returned **502** |
| `Cannot make words easier. Try later.` | Any other failure code: **500**, **503**, **504**, **400**, **422**, or a 200 with no `simplified` |
| `Cannot read this page. Open another page.` | No tab, or no content script (`chrome:`, `edge:`, the Web Store, or a tab opened before the extension was loaded) |
| `This app cannot be made easy. Try a normal web page.` | The URL is on `BLOCKED_SITES` (`status` `"blocked"`) |
| `This page is too big. You can allow big pages in Settings.` | The body is over `MAX_PAGE_CHARS` and **Allow big pages** is Off (`status` `"too_large"`) |

`busy` and `stale` replies stay on `Processing...` and poll `GET_STATUS` every 400 ms. Opening the panel on a blocked page stays `Ready` until **Make easy**. A failure is remembered on that tab (`lastFail` and `lastFailStatus`) until success, **Show original**, or a page change.

The panel re-reads status when the active tab changes (`tabs.onActivated`), when the active tab finishes loading (`tabs.onUpdated` with `status: "complete"`), and when `content.js` sends `STATUS_CHANGED`. Each re-sync cancels any older poll.

## Simplification level

Three ticks on `#levelSlider`.

| Value | Place on the slider | Prompt | Reading target |
| --- | --- | --- | --- |
| `1` | Left. Tooltip **Most simplified** | `HTML_RULES_1` (Simple) | About US grade 2–3 |
| `2` | Middle. Default | `HTML_RULES_2` (Standard) | About US grade 5 |
| `3` | Right. Tooltip **Least simplified** | `HTML_RULES_3` (Complex) | About US grade 6–8 |

The saved tick is `simplifyLevel` in `chrome.storage.local`. The POST body includes `level`. `RULES_BY_LEVEL` in `src/backend/prompts.py` maps the same numbers. A new run always sends the stashed original HTML.

Moving the slider only saves the new level. It re-runs the current page only when `Auto` is On and the page is already simplified.

## AI model

`content.js` reads `llmProvider` (`gemini` or `openai`, default `gemini`) and sends it as `provider`. The backend builds that provider for the request. The extension never sends `mock`. A backend without the matching key answers 500, and the panel shows `Cannot make words easier. Try later.`

Changing the model saves `llmProvider` and sends `CACHE_CLEAR`, so a page saved under the previous model is not reused.

## Auto-Simplify

`autoSimplify` in `chrome.storage.local`. Default Off.

- Off: simplify only from the panel button.
- On: `content.js` runs the same simplify work when a supported page loads, on same-document URL changes (`PAGE_CHANGED`, `popstate`, `hashchange`, after a 300 ms wait for the new DOM), and when a page is restored from the back-forward cache (`pageshow` with `persisted`) and is not already simplified. Turning On also sends one `RUN_SIMPLIFY` for the current tab. Changing the slider while On, on an already simplified tab, re-runs from the original.
- Before an automatic run, `content.js` sends `CACHE_PEEK`. On a hit it applies the saved page immediately. On a miss it waits `AUTO_DWELL_MS` (1.5 s) first. A full navigation away tears the content script down before that wait ends, so a page only glanced at is not sent. Backgrounding the tab, or a same-document route change during the wait, also cancels it.
- During the peek and the dwell, `content.js` reports `retrying: true`, so the panel shows `Processing...`.
- Turning Off does not rewrite the current page.
- **Show original** restores the current tab and does not write `autoSimplify`.

Skip `chrome:`, `edge:`, `about:`, and `moz-extension:` pages. Do not loop on an already simplified body. Do not apply a stale `/simplify` response after the URL has changed (`pageGen` check).

## Cache

Simplified pages are stored in IndexedDB, opened from the service worker. A content script's `indexedDB` would belong to the website, split per site and readable by that site. Opened from `background.js`, the database belongs to `chrome-extension://<id>`.

| | |
| --- | --- |
| Store | `aphasia-cache` (version 1) → `pages` |
| Key | `[href, level]` (fragment stripped; `http` and `https` only) |
| Value | `{ href, level, simplified, savedAt }` |
| Index | `bySavedAt`, used for eviction and expiry |
| Limit | `CACHE_LIMIT` 100 entries (about 31 KB each, so about 3 MB). Oldest write is evicted first |
| Expiry | `MAX_AGE_MS` 14 days. Expired entries are swept when the service worker starts. An expired entry found on read deletes every level for that href |
| When it runs | `cachePages` is On. Applies to manual clicks, `Refresh`, and automatic runs |
| Save pages Off | Sends `CACHE_CLEAR` and deletes every saved page. Later turning it On starts from an empty store. While Off, reads and writes are skipped |
| AI model change | Also sends `CACHE_CLEAR` |
| Bypass | `Refresh` sets `force: true`. The read is skipped. The new result is still written when Save pages is On |

Returning to a saved href at the same level reapplies the saved HTML without a POST.

**Show original** does not touch the cache. A later visit still gets the saved HTML. Pages are removed by expiry, the 100-entry cap, `Refresh` overwriting one entry, **Save pages** turned Off, or an AI model change.

`CACHE_DELETE` can drop every level for one href. Nothing in the panel sends it.

## Grab and replace

On `RUN_SIMPLIFY` or an automatic run, `content.js` sends the first original `document.body.innerHTML` to the service worker and replaces `document.body.innerHTML` only on success.

The original body and the simplified flag stay in `content.js` variables (`originalBody`, `isSimplified`), so page scripts cannot read them. Both are lost when the document unloads. That is the one-level undo behind **Show original**.

Sending `document.body.innerHTML` leaves `<head>` in place. The whole body is still one blob.

## Block list

`BLOCKED_SITES` in `background.js` lists web apps that rebuild their page with script: Gmail, Google Docs, Drive, Calendar, Meet, Chat, Keep, and Maps, Outlook, Teams, OneDrive, SharePoint, Office, Yahoo Mail, Proton Mail, WhatsApp Web, Messenger, Telegram Web, Slack, Discord channels, Notion, and the Figma and Canva editors. Replacing their body breaks the app, and the HTML is mostly UI.

- An entry's `host` matches that host and any subdomain. An entry with `paths` blocks only URLs whose path is, or starts with, one of those paths (for example `google.com` + `/maps`).
- The check runs first in `handleSimplify`, before the cache and the size limit. Nothing is read, written, or sent. The worker returns `{ "simplified": null, "status": "blocked" }`.
- There is no override. Auto-Simplify uses the same check.

## Page size limit

Before the backend call, `background.js` compares the body length with `MAX_PAGE_CHARS` (250,000 characters). A larger body is not sent. The worker returns `{ "simplified": null, "status": "too_large" }`. The sample pages in `tests/evidence` are under about 140 KB.

- The check runs after the cache lookup, so a large page saved earlier is still served from the cache.
- **Allow big pages** skips the check.
- Auto-Simplify uses the same check.

## Fetch

`background.js` is the only script that talks to the gateway.

```text
POST http://localhost:8080/simplify
body: { "text": html, "level": 1|2|3, "provider": "gemini"|"openai" }
```

On failure the worker returns `{ "simplified": null, "status": <code> }`. `0` means `fetch` threw. A 200 body with no `simplified` string is returned as `status` 500. Success returns `{ "simplified": html, "cached": true|false }` with no `status`. The worker does not read the backend `detail` text.

## Debug logging

`content.js` has `AH_DEBUG = true`. While it is on, Auto-Simplify steps are logged to the page console with the prefix `[AphasiaHelper]` (URLs, sizes, and timings, not page content). Set it to `false`, or remove `trace()`, when that logging is no longer needed.

## Privacy

The whole page body is sent to the gateway and then to Gemini or OpenAI. That is a third-party network hop.

The extension does not send cookies, credentials, or API keys. It does not log page content. It does not store a medical profile.

`chrome.storage.local` holds `autoSimplify`, `simplifyLevel`, `cachePages`, `allowLargePages`, `llmProvider`, and `userTokens`.

The page cache stores URLs and simplified HTML on the user's disk, under the extension origin. No website can read it, and it is not uploaded. It is not encrypted at rest, so anyone with access to the browser profile can read it. Entries expire after 14 days, the store holds at most 100 pages, and turning **Save pages** Off deletes them.

## JSON contract

Request:

```json
{
  "text": "<p>Your appointment is at 3pm on Tuesday.</p>",
  "level": 2,
  "provider": "gemini"
}
```

On the server, an omitted `level` defaults to `2` (must be 1–3) and an omitted `provider` defaults to `gemini`. The server also accepts `openai`, `gpt`, and `mock`. Anything else is HTTP 400.

Success:

```json
{
  "simplified": "<p>Your appointment is at 3pm on Tuesday.</p>"
}
```

With `"provider": "mock"` (curl only; the extension never sends it), `simplified` equals the input `text`. Extra JSON fields are rejected.
