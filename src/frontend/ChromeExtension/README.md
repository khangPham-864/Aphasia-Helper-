# Chrome extension

This folder is the live browser client. It is a Manifest V3 extension that opens as a **side panel**. It grabs the page HTML, posts it to the nginx gateway, and replaces the page body with simplified HTML. It does not import Python.

```text
side panel "Make easy" click, or Auto-Simplify
  → content.js reads the original document.body.innerHTML
  → background.js checks BLOCKED_SITES        (blocked → stop, "blocked")
  → background.js checks its IndexedDB cache
      hit  → skip straight to the last step
      miss → check MAX_PAGE_CHARS             (too big → stop, "too_large")
           → POST http://localhost:8080/simplify
             JSON { "text": html, "level": 1|2|3, "provider": "gemini"|"openai" }
             → nginx → FastAPI POST /simplify
           → background.js saves the result to IndexedDB
  → content.js replaces document.body.innerHTML with it, unmodified
```

## Structure

| File | Role |
| --- | --- |
| `manifest.json` | `side_panel.default_path` → `hello.html`; `host_permissions` for `localhost:8080` and `127.0.0.1:8080`; `service_worker` `background.js`; `content_scripts` → `content.js` on `<all_urls>`; permissions `sidePanel`, `activeTab`, `scripting`, `storage` (prefs), `unlimitedStorage` (page cache), `webNavigation` (same-document URL changes); `icons/*` exposed as `web_accessible_resources` |
| `hello.html` | Side panel markup: main view and Settings view |
| `popup.css` | Side panel layout |
| `popup.js` | Side panel status UI, buttons, prefs; never `fetch`es |
| `content.js` | Grab / replace `document.body.innerHTML`; Auto-Simplify on load, on same-document navigation and on bfcache restore |
| `background.js` | `fetch` to `http://localhost:8080/simplify`; block list; size limit; IndexedDB page cache; opens the side panel on toolbar click; `PAGE_CHANGED` on `onHistoryStateUpdated` |
| `icons/document-sparkle.png` | Toolbar icon and the side panel's Ready icon |
| `icons/check.png`, `icons/warning.png` | Side panel Done / Error icons |
| `icon.png` | Unused leftover from the first prototype |

The files are still named `popup.*` from when the UI was a popup. The UI is now a side panel: `background.js` calls `chrome.sidePanel.setPanelBehavior({ openPanelOnActionClick: true })`, so clicking the toolbar icon opens the panel, and it stays open across tab switches and navigations.

Do not import `.py`. Do not use native messaging. Do not fetch `:8000` or `:8765`.

## Messages

| Message | From → to | Purpose |
| --- | --- | --- |
| `RUN_SIMPLIFY` | panel → content | Simplify the current tab (cache-aware) |
| `REFRESH_SIMPLIFY` | panel → content | Simplify again, skipping the cache read (`force: true`) |
| `RESTORE_ORIGINAL` | panel → content | Put the original body back |
| `GET_STATUS` | panel → content | Returns `{ ok, processing, retrying, failed, failStatus, simplified, canRestore }` |
| `STATUS_CHANGED` | content → panel | Nudge: re-read status (sent on every state change) |
| `PAGE_CHANGED` | background → content | `history.pushState` / `replaceState` happened |
| `SIMPLIFY_TEXT` | content → background | `{ text, url, level, force, provider }` → `{ simplified, cached }` or `{ simplified: null, status }` |
| `CACHE_PEEK` | content → background | `{ url, level }` → `{ hit }`; read-only, used by Auto-Simplify |
| `CACHE_DELETE` | → background | Remove every level for one href (no caller in the UI yet) |
| `CACHE_CLEAR` | → background | Empty the cache (no caller in the UI yet) |

## Behaviours

### Side panel (`hello.html` / `popup.js`)

The panel is status UI and controls only. It never `fetch`es the gateway.

**Main view**

- Status icon, title `Aphasia Helper`, and status text.
- Level slider (see [Simplification level](#simplification-level)).
- `Auto` toggle (`autoSimplify`).
- `Save pages` toggle (`cachePages`, default On).
- One primary button:
  - Ready / Error: `Make easy` / `Try again` → `{ type: "RUN_SIMPLIFY" }`
  - Completed: `Show original` → `{ type: "RESTORE_ORIGINAL" }`
- A second, icon-only `Refresh` button (a circular arrow) appears next to the primary button only in the Completed state → `{ type: "REFRESH_SIMPLIFY" }`. It re-simplifies the current page skipping any saved copy, then overwrites that saved copy with the fresh result. Use it when a page has changed and the cached version is out of date.
- `Pin Aphasia Helper for easier access` hint, shown when `chrome.action.getUserSettings()` reports the icon is not on the toolbar.

While Processing, the slider, `Auto` and `Save pages` are disabled.

**Settings view** (gear button, top left; back arrow returns)

- `AI Model` select → `llmProvider` in `chrome.storage.local`: `gemini` (default) or `openai`. Sent as `provider` on every request.
- `Allow big pages` toggle → `allowLargePages` (default Off). See [Page size limit](#page-size-limit-backgroundjs).

**Status**

Status text: `Ready` → `Processing...` → `DONE!`, or one of five failure sentences. Status icons stay in `#iconArea`. The toolbar icon does not change. The button stays `Try again` for every failure.

| Sentence | When |
| --- | --- |
| `Cannot connect. Try later.` | `fetch` threw (`status` 0), or nginx returned **502** because the backend is down |
| `Cannot make words easier. Try later.` | Any other failure code: the backend answered **500**, **503**, **504**, **400** (e.g. unknown provider) or **422**, or a 200 with no `simplified` |
| `Cannot read this page. Open another page.` | No tab, or no content script (`chrome:`, `edge:`, the Web Store, or a tab opened before the extension was loaded) |
| `This app cannot be made easy. Try a normal web page.` | The URL is on `BLOCKED_SITES` (`status` `"blocked"`) |
| `This page is too big. You can allow big pages in Settings.` | The body HTML is over `MAX_PAGE_CHARS` and `Allow big pages` is Off (`status` `"too_large"`) |

`busy` and `stale` replies stay on `Processing...` and poll `GET_STATUS` every 400 ms. Opening the panel on a blocked page stays `Ready` until `Make easy`. A real failure is remembered on that tab (`lastFail` plus `lastFailStatus`) until success, `Show original`, or a page change, so the panel shows the same sentence when you come back to that tab.

**Keeping in sync.** Because the side panel stays mounted, it re-reads status (`GET_STATUS`) when the active tab changes (`tabs.onActivated`), when the active tab finishes loading (`tabs.onUpdated` with `status: "complete"`), and whenever `content.js` sends `STATUS_CHANGED`. Each re-sync cancels any older polling loop so a stale poll cannot mark the new page as an error.

### Simplification level

Three ticks on `#levelSlider`. Left (`1`) is least simplified. Right (`3`) is most simplified. Default is `2`.

The saved tick is `simplifyLevel` in `chrome.storage.local`. The POST body includes `level` `1` | `2` | `3`. Backend `RULES_BY_LEVEL` in `src/backend/prompts.py` maps these to least / medium / most. Re-simplify always sends the stashed original HTML, not already-simplified HTML.

Moving the slider only saves the new level. It re-runs the current page only when `Auto` is On and the page is already simplified.

### AI model

`llmProvider` (`gemini` | `openai`, default `gemini`) is read by `content.js` and sent as `provider` on every request. The backend builds that provider for the request, so it **overrides** the server's `LLM_PROVIDER` setting. The extension never sends `mock`, so a backend without `GEMINI_API_KEY` (or `OPENAI_API_KEY` when ChatGPT is chosen) answers 500 and the panel shows `Cannot make words easier. Try later.`

Switching model does not clear the cache, so a page saved with one model is still served after switching. Use `Refresh` to get the other model's version.

### Auto-Simplify

`Auto` is a boolean `autoSimplify` in `chrome.storage.local`. Default is Off.

- Off: simplify only from the panel button.
- On: `content.js` runs the same simplify work when a supported page loads, on same-document URL changes (`PAGE_CHANGED`, `popstate`, `hashchange`, after a 300 ms wait for the new DOM), and when a page is restored from the back/forward cache (`pageshow` with `persisted`) and is not already simplified. Turning On also sends one `RUN_SIMPLIFY` for the current tab. Changing the slider while On, on an already simplified tab, re-runs from the original.
- Before an automatic run, `content.js` sends `CACHE_PEEK`. On a cache hit it applies the saved page straight away. On a miss it waits `AUTO_DWELL_MS` (1.5 s) first. A full-page navigation away — clicking a search result, following a link — tears down the content script before that wait is up, so a page only glanced at is never sent. Backgrounding the tab or a same-document route change during the wait also cancels it.
- During the peek and the dwell `content.js` reports `retrying: true`, so the panel shows `Processing...` rather than `Ready`.
- Turning Off does not rewrite the current page.
- `Show original` restores the current tab and does not write `autoSimplify`.

Skip `chrome:`, `edge:`, `about:`, and `moz-extension:` pages. Do not loop on an already simplified body. Do not apply a stale `/simplify` response after the URL has changed (`pageGen` check).

### Cache (`background.js`)

Simplified pages are saved to IndexedDB, opened from the service worker.

This has to be the service worker. A content script's `indexedDB` belongs to
the **host page's** origin, so a cache opened in `content.js` would be written
into each website's own database, split per site and readable by that site's
own scripts. Opened from `background.js` it belongs to `chrome-extension://<id>`.

| | |
| --- | --- |
| Store | `aphasia-cache` (version 1) → `pages` |
| Key | `[href, level]` (fragment stripped; `http`/`https` only) |
| Value | `{ href, level, simplified, savedAt }` |
| Index | `bySavedAt` — used for eviction and expiry |
| Limit | `CACHE_LIMIT` 100 entries (~31 KB each, so ~3 MB); oldest *write* evicted first, not least recently read |
| Expiry | `MAX_AGE_MS` **14 days**; expired entries are swept when the service worker starts, and an expired entry found on read is deleted (all levels for that href) |
| Runs when | `cachePages` is On — applies to manual clicks, `Refresh`, and automatic runs alike, whether or not `Auto` is On |
| Off switch | `Save pages` toggle; Off stops reads and writes but keeps saved pages (turning it back On makes them available again) |
| Provider | Not part of the key — entries are shared across AI models |
| Bypass | `Refresh` sets `force: true`; `background.js` skips the read but still writes the fresh result back |

Returning to a saved href at the same level reapplies the saved HTML without a POST, whether reached by Back / Forward, a fresh navigation, or a later browser session.

`Show original` does **not** touch the cache. Restoring is "show me the original for now", not "this result was wrong", so a later visit still gets the saved HTML instantly. Saved pages are only removed by expiry, the 100-entry cap, or `Refresh` overwriting them.

### Grab and replace (`content.js`)

On `RUN_SIMPLIFY` or an automatic run, send the first original `document.body.innerHTML` to the background worker, and replace `document.body.innerHTML` with the returned HTML only on success.

The original body and the simplified flag are kept in `content.js` variables (`originalBody`, `isSimplified`), not in the DOM, so page scripts cannot read them. Both are lost when the document unloads; that is the one-level undo behind `Show original`.

Grabbing `document.body.innerHTML` (not the whole outerHTML) keeps `<head>` intact. This still sends the whole body as one blob; proper main-content extraction (Epic 2) is not done yet.

### Block list (`background.js`)

`BLOCKED_SITES` lists web apps that rebuild their page with script: Gmail, Google Docs / Drive / Calendar / Meet / Chat / Keep / Maps, Outlook, Teams, OneDrive, SharePoint, Office, Yahoo and Proton Mail, WhatsApp Web, Messenger, Telegram Web, Slack, Discord channels, Notion, and the Figma and Canva editors. Replacing their body breaks the app and the HTML is mostly UI, so a request is wasted tokens.

- An entry's `host` matches that host and any subdomain. An entry with `paths` blocks only URLs whose path is, or starts with, one of them (e.g. `google.com` + `/maps`).
- The check runs first in `handleSimplify`, before the cache and the size limit, so nothing is read, written or sent. The worker returns `{ "simplified": null, "status": "blocked" }`.
- There is no override. Auto-Simplify hits the same check.

### Page size limit (`background.js`)

Before calling the backend, `background.js` checks the length of the body HTML against `MAX_PAGE_CHARS` (250,000 characters). Anything larger, such as a long Wikipedia article, is not sent, and the worker returns `{ "simplified": null, "status": "too_large" }`. This saves tokens on pages that are slow and likely to fail anyway. The test pages in `tests/evidence` are all under ~140 KB.

- The check runs **after** the cache lookup, so a big page saved earlier is still served from the cache.
- `Allow big pages` in Settings skips the check.
- Auto-Simplify hits the same check.

### Fetch (`background.js`)

`background.js` is the only script that talks to the gateway.

```text
POST http://localhost:8080/simplify
body: { "text": html, "level": 1|2|3, "provider": "gemini"|"openai" }
```

Still one URL. Do not `fetch` from the panel or content script. Do not embed API keys. Do not read the backend `detail` text.

On failure the worker returns `{ "simplified": null, "status": <code> }` instead of throwing the status away. `0` means `fetch` threw. A 200 body with no `simplified` string is returned as `status` 500. Success returns `{ "simplified": html, "cached": true|false }` with no `status`.

### Debug logging

`content.js` has a temporary `AH_DEBUG = true` flag. While it is on, every Auto-Simplify step is logged to the page's console with the prefix `[AphasiaHelper]` (URLs, sizes and timings, not page content). Set it to `false`, or remove `trace()`, once the auto-run issue it was added for is closed.

### Privacy

Whole-page HTML (`document.body.innerHTML`) is sent to the gateway and the chosen LLM provider (Google Gemini or OpenAI). That is a third-party network hop, not on-device processing.

Do not send cookies, credentials, or API keys. Do not log page content. Do not store medical profiles.

`chrome.storage.local` holds only `autoSimplify`, `simplifyLevel`, `cachePages`, `allowLargePages`, and `llmProvider`.

The page cache does store page URLs and simplified page content, on the user's own disk, under the extension's origin (`chrome-extension://<id>`). No website can read it and none of it is sent anywhere. It is **not** encrypted at rest, so anyone with access to the browser profile directory can read it. Entries expire after 14 days, the store is capped at 100 pages, and `Save pages` turns caching off (saved pages are kept until they expire, but are not read or written while it is off).

## JSON contract

Request:

```json
{
  "text": "<p>Your appointment is at 3pm on Tuesday.</p>",
  "level": 2,
  "provider": "gemini"
}
```

On the server, an omitted `level` defaults to `2` (must be 1–3) and an omitted `provider` defaults to `gemini`. The server also accepts `openai` / `gpt` and `mock`; anything else is a 400.

Success response:

```json
{
  "simplified": "<p>Your appointment is at 3pm on Tuesday.</p>"
}
```

With `"provider": "mock"` (curl only — the extension never sends it), `simplified` equals the input `text`. Extra JSON fields are rejected (`extra="forbid"`).
