# Frontend Tests

Tests for the Chrome extension in `src/frontend/ChromeExtension/`.

## Two kinds of test

| Part | File | How |
|---|---|---|
| Service worker (`background.js`): request to the backend, block list, page size limit, cache | `background.test.mjs` | Automated |
| Side panel and page script (`popup.js`, `content.js`): buttons, Auto, levels, messages | `manual-test-cases.md` | By hand in Chrome |

The automated tests load the real `background.js` into Node with fake Chrome APIs, a fake IndexedDB (`fake-indexeddb`) and a fake `fetch`. They need no browser, no backend and no API key.

## What the automated tests check

- **Request:** the extension sends exactly `{ text, level, provider }` to `http://localhost:8080/simplify`. Bad levels become level 2, and the page URL is never sent.
- **Responses:** backend errors, a backend that cannot be reached, and empty results all become clear error codes, and nothing broken is saved.
- **Block list:** web apps such as Gmail and Google Docs are refused without a request, and look-alike domains are not blocked by mistake.
- **Page size limit:** pages over 250,000 characters are refused unless "Allow big pages" is on. A page that is already saved is still shown.
- **Cache ("Save pages"):**
  - A second visit uses the saved copy, and each level is saved separately.
  - Refresh skips the saved copy.
  - Nothing is saved when Save pages is off.
  - Copies older than 14 days are not used, and at most 100 pages are kept.
- **Page changes:** the tab is told when its URL changes without a reload.

## How to run

Needs Node.js 20 or later.

```bash
cd tests/frontend
npm install
npm test
```

Coverage:

```bash
npm run coverage
```

## Results

39 tests, all passing. `background.js` has 96% line coverage and 92% branch coverage. The full report is in `coverage-report.txt`. The uncovered lines are mostly `catch` blocks for browser storage errors.

Manual results are recorded in `manual-test-cases.md`.
