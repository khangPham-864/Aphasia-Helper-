# Manual Test Cases — Chrome Extension

The side panel (`popup.js`, `hello.html`) and the page script (`content.js`) work on live web pages, so they are tested by hand. The automated tests in `background.test.mjs` cover the service worker: the request, block list, size limit and cache.

## Setup

1. Start the backend from the repo root: `docker compose up --build`.
2. In Chrome, open `chrome://extensions`, turn on **Developer mode**, click **Load unpacked** and choose `src/frontend/ChromeExtension`.
3. Pin Aphasia Helper to the toolbar.

Test pages:
- Riverfire: https://www.brisbanefestival.com.au/events/riverfire-2026
- Services Australia: https://www.servicesaustralia.gov.au/school-years

**Result:** write Pass or Fail. For a Fail, describe what happened in Notes.

## Main controls

| ID | Feature | Steps | Expected result | Result | Tester | Date | Notes |
|---|---|---|---|---|---|---|---|
| M01 | Open the panel | Click the Aphasia Helper icon | Side panel opens. Status says "Ready". Main button says "Make easy" | | | | |
| M02 | Make easy | On Riverfire, click **Make easy** | Status shows "Processing...", then "DONE!". The page is replaced with the simplified version. The button changes to "Show original" | | | | |
| M03 | Show original | After M02, click **Show original** | The original page comes back exactly as before. The button changes back to "Make easy" | | | | |
| M04 | Levels | Move the slider to each end and click **Make easy** each time | Left ("Most simplified") gives the shortest, simplest page. Right ("Least simplified") keeps the most detail | | | | |
| M05 | Refresh | After a page is simplified, click the Refresh button | The page is simplified again with a new request, not taken from the saved copy | | | | |
| M06 | Settings view | Click the settings button, then **Back** | Settings opens and Back returns to the main view | | | | |

## Auto

| ID | Feature | Steps | Expected result | Result | Tester | Date | Notes |
|---|---|---|---|---|---|---|---|
| M07 | Turn Auto on | Turn **Auto** on while on a normal page | The current page is simplified straight away | | | | |
| M08 | Auto on a new page | With Auto on, open another page and stay on it | After about 1.5 seconds, the page is simplified without clicking | | | | |
| M09 | Auto ignores quick visits | With Auto on, open a page and leave it within 1 second | No request is made for that page | | | | |
| M10 | Change level with Auto on | With Auto on and a page simplified, move the slider | The page is simplified again at the new level | | | | |
| M11 | Auto off | Turn **Auto** off and open a new page | Nothing happens until **Make easy** is clicked | | | | |
| M12 | In-app navigation | With Auto on, move between pages on a single-page site without a full reload | Each new page is simplified | | | | |

## Save pages (cache)

| ID | Feature | Steps | Expected result | Result | Tester | Date | Notes |
|---|---|---|---|---|---|---|---|
| M13 | Saved page | Simplify Riverfire, click **Show original**, then **Make easy** again | The simplified page appears almost instantly, without waiting for the model | | | | |
| M14 | Save pages off | Turn **Save pages** off and repeat M13 | The page is sent to the model again | | | | |
| M15 | Change AI model | In Settings, change **AI Model**, then simplify a saved page | Saved pages are cleared and the page is simplified with the new model | | | | |

## Limits and error messages

| ID | Feature | Steps | Expected result | Result | Tester | Date | Notes |
|---|---|---|---|---|---|---|---|
| M16 | Blocked site | Open Gmail or Google Docs and click **Make easy** | Message: "This app cannot be made easy. Try a normal web page." No request is made | | | | |
| M17 | Big page | Open a very long Wikipedia article and click **Make easy** | Message: "This page is too big. You can allow big pages in Settings." | | | | |
| M18 | Allow big pages | Turn on **Allow big pages** in Settings and repeat M17 | The page is sent for simplifying | | | | |
| M19 | Backend down | Stop the backend (`docker compose down`) and click **Make easy** | Message: "Cannot connect. Try later." The main button says "Try again" | | | | |
| M20 | Browser page | Open `chrome://extensions` and click **Make easy** | Message: "Cannot read this page. Open another page." Nothing breaks | | | | |
| M21 | Ad-heavy page | Simplify an ad-heavy page, such as a Fandom wiki page | Ads are removed and the main content is kept (see `design/ad-page-Testing/`) | | | | |

## Help and accessibility

| ID | Feature | Steps | Expected result | Result | Tester | Date | Notes |
|---|---|---|---|---|---|---|---|
| M22 | Tooltips | Hover over each button, toggle and slider icon | Each shows a short plain-English tip, e.g. "Remember pages you already made easy" | | | | |
| M23 | Keyboard | Use Tab, Enter and Space only | Every control can be reached and used, and the focus is visible | | | | |
| M24 | Pin hint | Unpin the extension and open the panel | "Pin Aphasia Helper for easier access" is shown | | | | |

## Token top-up (mock)

| ID | Feature | Steps | Expected result | Result | Tester | Date | Notes |
|---|---|---|---|---|---|---|---|
| M25 | Buy tokens | In Settings, click **Get more tokens**, choose a plan, click **Pay Now** | Loading and then a success message are shown, and the balance increases. No real payment is made | | | | |
| M26 | Cancel | Open the plan window and click **Cancel** | The window closes and the balance does not change | | | | |
