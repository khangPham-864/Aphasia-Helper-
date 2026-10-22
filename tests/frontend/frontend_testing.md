# Frontend tests

## Protocol

**Purpose.** This suite exists so the panel shows the right sentence for each failure, the slider only keeps levels 1, 2, and 3, a blocked app is not sent, the cache key ignores `#fragment`, and a body over 250,000 characters is not sent unless Allow big pages is on.

**Under test.** A copy of those checks in `tests/frontend/fe.test.js`.

**Left unchanged.** `src/frontend/ChromeExtension`.

**Setup.** Node test runner. No browser. No backend. Cache and `fetch` in FE-09 are supplied inside the test file.

**Steps.**

```text
node --test tests/frontend/fe.test.js
```

**Pass rule.** Each copied check returns the value in the oracle column.

## Result

Run on 22 October 2026. 9 passed.

| Test ID | Technique | Requirement or coverage target | Prefix/setup | Test input/action | Expected result/oracle | Actual result | Pass/Fail | Interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FE-01 | Equivalence classes | `messageForFailure` named codes | Copy in `tests/frontend/fe.test.js` | `"page"`, `"too_large"`, `"blocked"`, `0`, `502` | `Cannot read this page. Open another page.` / `This page is too big. You can allow big pages in Settings.` / `This app cannot be made easy. Try a normal web page.` / `Cannot connect. Try later.` for both `0` and `502` | Those five sentences | Pass | Matched the oracle |
| FE-02 | Complement class | Other failure codes | Copy in `tests/frontend/fe.test.js` | `400`, `422`, `500`, `503`, `504` | `Cannot make words easier. Try later.` | That sentence for each code | Pass | Matched the oracle |
| FE-03 | Boundary | `clampLevel` | Copy in `tests/frontend/fe.test.js` | `1`, `2`, `3`, then `0`, `4`, `"2"`, `null` | `1`–`3` unchanged. `"2"` becomes `2`. The rest become `2` | Those values | Pass | Matched the oracle |
| FE-04 | Equivalence classes | Block-list hosts | Copy in `tests/frontend/fe.test.js` | `https://mail.google.com/`, `https://docs.google.com/document/d/1` | Both blocked | Both blocked | Pass | Matched the oracle |
| FE-05 | Boundary | Block-list paths | Copy in `tests/frontend/fe.test.js` | `https://www.google.com/maps`, `https://www.google.com/maps/place/x`, `https://www.google.com/search`, `https://www.figma.com/design/abc`, `https://www.figma.com/files` | Maps URLs blocked. `/search` allowed. `/design` blocked. `/files` allowed | Those five results | Pass | Matched the oracle |
| FE-06 | Subdomain rule | Host suffix match | Copy in `tests/frontend/fe.test.js` | `https://evil-notion.so/`, `https://www.notion.so/` | The first is allowed. The second is blocked | Allowed, then blocked | Pass | Matched the oracle |
| FE-07 | Invalid class | `cacheUrl` | Copy in `tests/frontend/fe.test.js` | `chrome://extensions`, `about:blank`, `""` | `null` | `null` for each | Pass | Matched the oracle |
| FE-08 | Metamorphic | `cacheUrl` fragment | Copy in `tests/frontend/fe.test.js` | `https://example.com/a` and the same URL plus `#section` | Same key | Both keys were `https://example.com/a` | Pass | Matched the oracle |
| FE-09 | Boundary | `MAX_PAGE_CHARS` of 250000 | Copy in `tests/frontend/fe.test.js`. Cache miss, then a cache hit | Lengths 250000 and 250001, Allow big pages off, then on | 250000 is sent. 250001 returns `too_large` unless Allow big pages is on. A cache hit returns before this check | Fetch once at 250000. `too_large` and no fetch at 250001. Fetch once when Allow big pages is on. Cache hit returned `<p>saved</p>` with no fetch | Pass | Matched the oracle |

The copy returned the five named sentences, and 400, 422, 500, 503, and 504 all returned `Cannot make words easier. Try later.` Levels 1, 2, and 3 stayed. `0`, `4`, and `null` became 2. `"2"` became 2. Gmail and Google Docs were blocked. `/maps` and `/maps/place/x` were blocked. `/search` was not. Figma `/design/abc` was blocked. Figma `/files` was not. `evil-notion.so` was allowed. `www.notion.so` was blocked. `chrome://extensions`, `about:blank`, and `""` produced a null cache key. `https://example.com/a` and the same URL plus `#section` produced one key. A body of 250,000 characters was sent. 250,001 characters returned `too_large` and was not sent, unless Allow big pages was on. A cache hit returned `<p>saved</p>` and was not sent.
