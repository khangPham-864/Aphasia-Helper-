# Frontend tests

## Protocol

**Purpose.** This suite checks that the service worker sends only `text`, `level`, and `provider`, refuses blocked pages and pages over 250,000 characters, and stores a page only when Save pages is on, the URL is `http` or `https`, the result is non-empty, the entry is under 14 days, and the store is within 100 pages. FE-01 and FE-02 check the panel sentences. The slider only keeps levels 1, 2, and 3.

**Under test.** FE-01 through FE-09 are a copy in `tests/frontend/fe.test.js`. FE-10 through FE-17 load the real `background.js` from `tests/frontend/background.test.mjs`, with fake Chrome, IndexedDB, and `fetch`.

**Files.**

| File | IDs |
| --- | --- |
| `fe.test.js` | FE-01, FE-02, FE-03, FE-04, FE-05, FE-06, FE-07, FE-08, FE-09 |
| `background.test.mjs` | FE-10, FE-11, FE-12, FE-13, FE-14, FE-15, FE-16, FE-17 |

**Left unchanged.** `src/frontend/ChromeExtension`.

**Setup.** Node test runner. No browser. No backend. No API key.

**Steps.**

```text
node --test tests/frontend/fe.test.js tests/frontend/background.test.mjs
```

`tests/frontend/package.json` runs the same two files. The log is `tests/frontend/test-run.txt`.

**Pass rule.** Each check returns the value in the oracle column.

## Result

Run on 22 October 2026. 17 passed.

| Test ID | File | Technique | Requirement or coverage target | Prefix/setup | Test input/action | Expected result/oracle | Actual result | Pass/Fail | Interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FE-01 | `fe.test.js` | Equivalence classes | `messageForFailure` named codes | Copy in `fe.test.js` | `"page"`, `"too_large"`, `"blocked"`, `0`, `502` | `Cannot read this page. Open another page.` / `This page is too big. You can allow big pages in Settings.` / `This app cannot be made easy. Try a normal web page.` / `Cannot connect. Try later.` for both `0` and `502` | Those five sentences | Pass | Matched the oracle |
| FE-02 | `fe.test.js` | Complement class | Other failure codes | Copy in `fe.test.js` | `400`, `422`, `500`, `503`, `504` | `Cannot make words easier. Try later.` | That sentence for each code | Pass | Matched the oracle |
| FE-03 | `fe.test.js` | Boundary | `clampLevel` | Copy in `fe.test.js` | `1`, `2`, `3`, then `0`, `4`, `"2"`, `null` | `1`–`3` unchanged. `"2"` becomes `2`. The rest become `2` | Those values | Pass | Matched the oracle |
| FE-04 | `fe.test.js` | Equivalence classes | Block-list hosts | Copy in `fe.test.js` | `https://mail.google.com/`, `https://docs.google.com/document/d/1` | Both blocked | Both blocked | Pass | Matched the oracle |
| FE-05 | `fe.test.js` | Boundary | Block-list paths | Copy in `fe.test.js` | `https://www.google.com/maps`, `https://www.google.com/maps/place/x`, `https://www.google.com/search`, `https://www.figma.com/design/abc`, `https://www.figma.com/files` | Maps URLs blocked. `/search` allowed. `/design` blocked. `/files` allowed | Those five results | Pass | Matched the oracle |
| FE-06 | `fe.test.js` | Subdomain rule | Host suffix match | Copy in `fe.test.js` | `https://evil-notion.so/`, `https://www.notion.so/` | The first is allowed. The second is blocked | Allowed, then blocked | Pass | Matched the oracle |
| FE-07 | `fe.test.js` | Invalid class | `cacheUrl` | Copy in `fe.test.js` | `chrome://extensions`, `about:blank`, `""` | `null` | `null` for each | Pass | Matched the oracle |
| FE-08 | `fe.test.js` | Metamorphic | `cacheUrl` fragment | Copy in `fe.test.js` | `https://example.com/a` and the same URL plus `#section` | Same key | Both keys were `https://example.com/a` | Pass | Matched the oracle |
| FE-09 | `fe.test.js` | Boundary | `MAX_PAGE_CHARS` of 250000 | Copy in `fe.test.js`. Cache miss, then a cache hit | Lengths 250000 and 250001, Allow big pages off, then on | 250000 is sent. 250001 returns `too_large` unless Allow big pages is on. A cache hit returns before this check | Fetch once at 250000. `too_large` and no fetch at 250001. Fetch once when Allow big pages is on. Cache hit returned `&lt;p&gt;saved&lt;/p&gt;` with no fetch | Pass | Matched the oracle |
| FE-10 | `background.test.mjs` | Contract | POST body | Real `background.js`, fake `fetch` | Level 1 and provider `openai`. Then a missing provider. Then level 9 | Body keys are exactly `text`, `level`, `provider`, sent to `http://localhost:8080/simplify`. A missing provider is `gemini`. Level 9 is sent as 2. The page URL is not in the body | Three posts to that URL. Keys were `text`, `level`, `provider`. Level 1 used `openai`. The missing provider was `gemini`. Level 9 was sent as 2. No `url` field | Pass | Matched the oracle |
| FE-11 | `background.test.mjs` | Equivalence class | Backend response | Fake `fetch` | HTTP 400, 422, 500, 502, 503, 504. A thrown `fetch`. An empty `simplified` string. A 503 | Each HTTP code comes back as `{ simplified: null, status }`. A thrown `fetch` is status 0. An empty string is status 500 and is not saved. A 503 is not saved | Those six codes came back with `simplified: null` and that status. The thrown fetch was status 0. The empty string was status 500. The store stayed empty for the empty string and for every error status, including 503 | Pass | Matched the oracle |
| FE-12 | `background.test.mjs` | Equivalence class | Blocked host makes no request | | `https://mail.google.com/mail/u/0/` | `{ simplified: null, status: "blocked" }`, no `fetch`, nothing written | That result, no fetch, and an empty store | Pass | Matched the oracle |
| FE-13 | `background.test.mjs` | Cache | Hit, fragment, level, refresh | | Second visit. `#top` then `#bottom`. Level 1 then level 2. `force: true` | The second visit is cached and `fetch` runs once. The two fragments share one entry. The two levels each call `fetch`. Refresh skips the saved copy and stores the new HTML | The second visit was cached after one fetch, and the store had one entry. Level 1 fetched again. `force: true` stored `&lt;p&gt;fresh&lt;/p&gt;` | Pass | Matched the oracle |
| FE-14 | `background.test.mjs` | Cache | What is not stored | Save pages off. Then a `file://` URL | Two visits with Save pages off. One `file://` visit | Save pages off calls the backend twice and stores nothing. `file://` can be simplified and is not stored | Two fetches and an empty store. `file:///C:/page.html` returned the HTML, was not stored, and a second visit fetched again | Pass | Matched the oracle |
| FE-15 | `background.test.mjs` | Boundary | Age and size of the store | An entry 15 days old. 100 entries, then one more. Startup sweep | Read, then write, then sweep | An entry older than 14 days is not used. The store stays at 100 and drops the oldest. Startup removes expired entries and keeps fresh ones | The 15-day entry was not used and the new HTML was fetched. After 101 pages the store had 100 and the oldest URL was gone. The next URL was still cached. Sweep left only the fresh entry | Pass | Matched the oracle |
| FE-16 | `background.test.mjs` | Cache messages | `CACHE_PEEK`, `CACHE_DELETE`, `CACHE_CLEAR` | | Peek the saved level and another level. Peek with Save pages off. Delete one page. Clear the store | Peek is a hit only for that URL and level. Peek is a miss when Save pages is off. Delete removes every level of that page only. Clear removes every page | Peek hit level 2 of page `a` and missed level 1. Peek missed when Save pages was off. Delete removed both levels of page `b` and left page `a`. Clear removed page `a` | Pass | Matched the oracle |
| FE-17 | `background.test.mjs` | Page change | History API | | Top frame, tab 7. Then an iframe | The top frame sends `PAGE_CHANGED` to that tab. The iframe sends nothing | The top frame sent `PAGE_CHANGED` to tab 7. The iframe sent nothing | Pass | Matched the oracle |

The copy in `fe.test.js` returned the five named sentences, and 400, 422, 500, 503, and 504 all returned `Cannot make words easier. Try later.` Levels 1, 2, and 3 stayed. `0`, `4`, and `null` became 2. `"2"` became 2. Gmail and Google Docs were blocked. `/maps` and `/maps/place/x` were blocked. `/search` was not. Figma `/design/abc` was blocked. Figma `/files` was not. `evil-notion.so` was allowed. `www.notion.so` was blocked. `chrome://extensions`, `about:blank`, and `""` produced a null cache key. `https://example.com/a` and the same URL plus `#section` produced one key. A body of 250,000 characters was sent. 250,001 characters returned `too_large` and was not sent, unless Allow big pages was on. A cache hit returned `<p>saved</p>` and was not sent. The loaded `background.js` posted only `text`, `level`, and `provider` to `http://localhost:8080/simplify`. A missing provider was `gemini`. Level 9 was sent as 2. The page URL was not in the body. HTTP 400, 422, 500, 502, 503, and 504 came back as `{ simplified: null, status }` and were not stored. The worker logged each of those failures, and the checks still passed. A thrown `fetch` was status 0. An empty `simplified` string was status 500 and was not stored. `https://mail.google.com/mail/u/0/` returned `blocked` with no fetch and nothing stored. `#top` and `#bottom` shared one cache entry. Level 1 and level 2 were stored separately. `force: true` skipped the saved copy and stored `<p>fresh</p>`. Save pages off fetched twice and stored nothing. `file:///C:/page.html` was simplified and was not stored. An entry 15 days old was not used. The 101st page left the store at 100 and dropped the oldest. Sweep removed the expired entry and kept the fresh one. `CACHE_PEEK` hit only the saved URL and level, and missed when Save pages was off. `CACHE_DELETE` removed both levels of that page and left the other page. `CACHE_CLEAR` removed every page. A top-frame history change on tab 7 sent `PAGE_CHANGED`. An iframe sent nothing.
