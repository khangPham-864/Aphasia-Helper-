// content.js
// Injected into every page (see manifest.json content_scripts). On load, if
// Auto-Simplify is On, runs the same simplify path as the popup button.
// Same-document navigations (SPA next/back) reuse this script: PAGE_CHANGED /
// popstate / hashchange reset the previous route, then re-run.
// Otherwise sits idle until the popup tells it to run, then grabs the page's
// body content, asks the background worker to simplify it, and replaces the
// page in place.
//
// The simplified-page cache is NOT here. It lives in background.js on
// IndexedDB, so it survives navigation and browser restarts, and so it is
// stored under the extension's own origin instead of the website's. This
// script no longer knows or cares whether a response was cached.
//
// Grabbing document.body.innerHTML (not the whole outerHTML) keeps <head>
// intact — page charset, viewport, and stylesheets survive. Note this is
// still the whole body as one blob; a real page can be large enough to be
// slow or hit the model's limits. Epic 2 (proper content extraction — main
// content only, skip nav/ads) is what actually fixes that; treat this as a
// working end-to-end path to build on, not the final version.

let simplifyInFlight = false;
let lastFail = false;
let awaitingAutoRetry = false;
let pageGen = 0;
let lastHref = location.href;
let pageChangeTimer = null;
let dwellTimer = null;

// Auto-Simplify waits this long before spending a request, so a page only
// glanced at — a search results page, a redirect hop — never gets simplified.
// Cancelled outright if the tab is navigated away from or backgrounded first.
const AUTO_DWELL_MS = 1500;

// One-level undo for the current document only. Both die with the document,
// exactly as the old data-* attributes did — but a page script cannot read
// these, and the original body is no longer serialised into the DOM.
let originalBody = null;
let isSimplified = false;

const BLOCKED_PROTOCOLS = new Set([
  "chrome:",
  "edge:",
  "about:",
  "moz-extension:",
]);

function clampLevel(value) {
  const n = Number(value);
  if (n === 1 || n === 2 || n === 3) return n;
  return 2;
}

function applySimplified(html) {
  document.body.innerHTML = html;
  isSimplified = true;
  lastFail = false;
}

function resetPageFlags() {
  originalBody = null;
  isSimplified = false;
  simplifyInFlight = false;
  lastFail = false;
}

function reply(sendResponse, payload) {
  if (sendResponse) sendResponse(payload);
}

// force skips straight to the backend, bypassing a cache hit — used by the
// popup's Refresh action. Auto-Simplify and the normal "Make easy" click
// both leave this false, so they get the cached result when one exists.
function runSimplifyWork(sendResponse, { force = false } = {}) {
  if (simplifyInFlight) {
    reply(sendResponse, { ok: false, reason: "busy" });
    return;
  }

  const gen = pageGen;
  simplifyInFlight = true;
  // Always send the first original so a later level change does not rewrite
  // already-simplified HTML.
  const stashOriginal = originalBody || document.body.innerHTML;
  const href = location.href;

  function send(level) {
    chrome.runtime.sendMessage(
      { type: "SIMPLIFY_TEXT", text: stashOriginal, url: href, level, force },
      (response) => {
        if (gen !== pageGen) {
          reply(sendResponse, { ok: false, reason: "stale" });
          return;
        }

        simplifyInFlight = false;

        if (chrome.runtime.lastError || !response || !response.simplified) {
          lastFail = true;
          reply(sendResponse, { ok: false, reason: "failed" });
          return;
        }

        originalBody = stashOriginal;
        applySimplified(response.simplified);
        reply(sendResponse, { ok: true });
      }
    );
  }

  if (!chrome.storage || !chrome.storage.local) {
    send(2);
    return;
  }

  chrome.storage.local.get({ simplifyLevel: 2 }, (stored) => {
    if (gen !== pageGen) {
      reply(sendResponse, { ok: false, reason: "stale" });
      return;
    }
    send(clampLevel(stored && stored.simplifyLevel));
  });
}

function maybeAutoSimplify() {
  clearTimeout(dwellTimer);
  dwellTimer = null;

  if (BLOCKED_PROTOCOLS.has(location.protocol) || !chrome.storage || !chrome.storage.local) {
    awaitingAutoRetry = false;
    return;
  }

  chrome.storage.local.get({ autoSimplify: false }, (stored) => {
    if (
      chrome.runtime.lastError ||
      !stored.autoSimplify ||
      isSimplified ||
      simplifyInFlight
    ) {
      awaitingAutoRetry = false;
      return;
    }

    // Stay "retrying" (from the popup's point of view) for the whole dwell —
    // only decided once the timer below actually fires or is cancelled.
    const gen = pageGen;
    dwellTimer = setTimeout(() => {
      dwellTimer = null;
      awaitingAutoRetry = false;

      if (gen !== pageGen) return; // navigated away during the dwell
      if (document.hidden) return; // tab backgrounded during the dwell
      if (isSimplified || simplifyInFlight) return;

      runSimplifyWork();
    }, AUTO_DWELL_MS);
  });
}

function handlePageChange() {
  if (BLOCKED_PROTOCOLS.has(location.protocol)) return;
  if (location.href === lastHref) return;

  lastHref = location.href;
  pageGen += 1;
  resetPageFlags();

  clearTimeout(pageChangeTimer);
  clearTimeout(dwellTimer);
  dwellTimer = null;
  awaitingAutoRetry = true;
  pageChangeTimer = setTimeout(() => {
    maybeAutoSimplify();
  }, 300);
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type === "GET_STATUS") {
    sendResponse({
      ok: true,
      processing: simplifyInFlight,
      retrying: awaitingAutoRetry,
      failed: lastFail,
      simplified: isSimplified,
      canRestore: Boolean(originalBody),
    });
    return;
  }

  if (message.type === "RESTORE_ORIGINAL") {
    if (!originalBody) {
      sendResponse({ ok: false });
      return;
    }

    document.body.innerHTML = originalBody;
    originalBody = null;
    isSimplified = false;
    lastFail = false;

    // The cached simplified version is left alone. Restoring is "show me the
    // original for now", not "this result was wrong" — a later visit still
    // gets the cached HTML instantly rather than paying for it again.

    sendResponse({ ok: true });
    return;
  }

  if (message.type === "PAGE_CHANGED") {
    handlePageChange();
    return;
  }

  if (message.type === "REFRESH_SIMPLIFY") {
    runSimplifyWork(sendResponse, { force: true });
    return true; // keep the message channel open for the async response
  }

  if (message.type !== "RUN_SIMPLIFY") return;

  runSimplifyWork(sendResponse);
  return true; // keep the message channel open for the async response
});

window.addEventListener("popstate", handlePageChange);
window.addEventListener("hashchange", handlePageChange);
window.addEventListener("pageshow", (event) => {
  if (event.persisted) {
    lastHref = location.href;
  }
});

maybeAutoSimplify();
