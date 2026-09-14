// content.js
// Injected into every page (see manifest.json content_scripts). On load, if
// Auto-Simplify is On, runs the same simplify path as the popup button.
// Same-document navigations (SPA next/back) reuse this script: PAGE_CHANGED /
// popstate / hashchange reset the previous route, then cache-hit or auto-run.
// Otherwise sits idle until the popup tells it to run, then grabs the page's
// body content, asks the background worker to simplify it, and replaces the
// page in place.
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
const pageCache = new Map();
const PAGE_CACHE_LIMIT = 10;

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

function rememberPage(href, entry) {
  pageCache.delete(href);
  pageCache.set(href, entry);
  while (pageCache.size > PAGE_CACHE_LIMIT) {
    const oldest = pageCache.keys().next().value;
    pageCache.delete(oldest);
  }
}

function applyCachedPage(entry) {
  lastFail = false;
  document.documentElement.dataset.sidOriginalBody = entry.original;
  document.documentElement.dataset.sidSimplified = "1";
  document.body.innerHTML = entry.simplified;
}

function resetPageFlags() {
  delete document.documentElement.dataset.sidOriginalBody;
  delete document.documentElement.dataset.sidSimplified;
  simplifyInFlight = false;
  lastFail = false;
}

function reply(sendResponse, payload) {
  if (sendResponse) sendResponse(payload);
}

function runSimplifyWork(sendResponse) {
  if (simplifyInFlight) {
    reply(sendResponse, { ok: false, reason: "busy" });
    return;
  }

  const gen = pageGen;
  simplifyInFlight = true;
  // Always send the first original so a later level change does not rewrite
  // already-simplified HTML. Not chrome.storage; current-tab only.
  const stashOriginal =
    document.documentElement.dataset.sidOriginalBody || document.body.innerHTML;
  const href = location.href;

  function send(level) {
    chrome.runtime.sendMessage({ type: "SIMPLIFY_TEXT", text: stashOriginal }, (response) => {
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

      lastFail = false;
      rememberPage(href, {
        original: stashOriginal,
        simplified: response.simplified,
        level,
      });
      // One-level undo for the current tab only. Not chrome.storage; not a stack.
      document.documentElement.dataset.sidOriginalBody = stashOriginal;
      document.documentElement.dataset.sidSimplified = "1";
      document.body.innerHTML = response.simplified;
      reply(sendResponse, { ok: true });
    });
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
  if (BLOCKED_PROTOCOLS.has(location.protocol) || !chrome.storage || !chrome.storage.local) {
    awaitingAutoRetry = false;
    return;
  }

  chrome.storage.local.get({ autoSimplify: false, simplifyLevel: 2 }, (stored) => {
    awaitingAutoRetry = false;
    if (chrome.runtime.lastError) return;
    if (!stored.autoSimplify) return;

    const entry = pageCache.get(location.href);
    const level = clampLevel(stored.simplifyLevel);
    if (entry && entry.level === level) {
      applyCachedPage(entry);
      return;
    }

    if (document.documentElement.dataset.sidSimplified === "1") return;
    if (simplifyInFlight) return;
    runSimplifyWork();
  });
}

function handlePageChange() {
  if (BLOCKED_PROTOCOLS.has(location.protocol)) return;
  if (location.href === lastHref) return;

  lastHref = location.href;
  pageGen += 1;
  resetPageFlags();

  clearTimeout(pageChangeTimer);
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
      simplified: document.documentElement.dataset.sidSimplified === "1",
      canRestore: Boolean(document.documentElement.dataset.sidOriginalBody),
    });
    return;
  }

  if (message.type === "RESTORE_ORIGINAL") {
    const original = document.documentElement.dataset.sidOriginalBody;
    if (!original) {
      sendResponse({ ok: false });
      return;
    }

    document.body.innerHTML = original;
    delete document.documentElement.dataset.sidOriginalBody;
    delete document.documentElement.dataset.sidSimplified;
    lastFail = false;
    pageCache.delete(location.href);
    sendResponse({ ok: true });
    return;
  }

  if (message.type === "PAGE_CHANGED") {
    handlePageChange();
    return;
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
