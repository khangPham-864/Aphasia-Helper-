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
let lastFailStatus = null;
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

// --- TEMPORARY DIAGNOSTICS — set AH_DEBUG to false (or delete this block and
// --- every trace() call) once the auto-run issue is resolved.
const AH_DEBUG = true;
function trace(...args) {
  if (AH_DEBUG) console.log("[AphasiaHelper]", ...args);
}

function clampLevel(value) {
  const n = Number(value);
  if (n === 1 || n === 2 || n === 3) return n;
  return 2;
}

function applySimplified(html) {
  document.body.innerHTML = html;
  isSimplified = true;
  lastFail = false;
  lastFailStatus = null;
}

function resetPageFlags() {
  originalBody = null;
  isSimplified = false;
  simplifyInFlight = false;
  lastFail = false;
  lastFailStatus = null;
}

function reply(sendResponse, payload) {
  if (sendResponse) sendResponse(payload);
}

// The side panel stays open across navigations and has no way to know this
// page started or finished work on its own. Polling only covers the window
// after it already knows something is running, so push a nudge on every state
// transition and let it re-read status.
function notifyStatusChanged() {
  try {
    chrome.runtime.sendMessage({ type: "STATUS_CHANGED" }, () => {
      void chrome.runtime.lastError;
    });
  } catch (_err) {
    // Extension context can be gone mid-navigation; nothing to do.
  }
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
  notifyStatusChanged(); // work has started — let the panel show Processing
  // Always send the first original so a later level change does not rewrite
  // already-simplified HTML.
  const stashOriginal = originalBody || document.body.innerHTML;
  const href = location.href;

  function send(level, provider = "gemini") {
    trace("sending SIMPLIFY_TEXT", { level, force, bytes: stashOriginal.length, href, provider });
    chrome.runtime.sendMessage(
      { type: "SIMPLIFY_TEXT", text: stashOriginal, url: href, level, force, provider },
      (response) => {
        trace("SIMPLIFY_TEXT responded", {
          hasResponse: Boolean(response),
          cached: response && response.cached,
          simplifiedBytes: response && response.simplified ? response.simplified.length : 0,
          lastError: chrome.runtime.lastError && chrome.runtime.lastError.message,
        });

        if (gen !== pageGen) {
          reply(sendResponse, { ok: false, reason: "stale" });
          return;
        }

        simplifyInFlight = false;

        if (chrome.runtime.lastError || !response || !response.simplified) {
          trace("FAILED: no usable response");
          lastFail = true;
          lastFailStatus = response ? response.status : null;
          notifyStatusChanged();
          reply(sendResponse, { ok: false, reason: "failed", status: lastFailStatus });
          return;
        }

        originalBody = stashOriginal;
        applySimplified(response.simplified);
        notifyStatusChanged();
        reply(sendResponse, { ok: true });
      }
    );
  }

  if (!chrome.storage || !chrome.storage.local) {
    send(2);
    return;
  }

  chrome.storage.local.get({ simplifyLevel: 2, llmProvider: "gemini" }, (stored) => {
    if (gen !== pageGen) {
      reply(sendResponse, { ok: false, reason: "stale" });
      return;
    }
    send(clampLevel(stored && stored.simplifyLevel), stored && stored.llmProvider);
  });
}

function maybeAutoSimplify() {
  trace("maybeAutoSimplify() called", { href: location.href, pageGen });
  clearTimeout(dwellTimer);
  dwellTimer = null;

  if (BLOCKED_PROTOCOLS.has(location.protocol) || !chrome.storage || !chrome.storage.local) {
    trace("BAIL: blocked protocol or no chrome.storage", location.protocol);
    awaitingAutoRetry = false;
    notifyStatusChanged();
    return;
  }

  chrome.storage.local.get({ autoSimplify: false, simplifyLevel: 2 }, (stored) => {
    trace("prefs read", {
      autoSimplify: stored && stored.autoSimplify,
      simplifyLevel: stored && stored.simplifyLevel,
      isSimplified,
      simplifyInFlight,
      lastError: chrome.runtime.lastError && chrome.runtime.lastError.message,
    });

    if (
      chrome.runtime.lastError ||
      !stored.autoSimplify ||
      isSimplified ||
      simplifyInFlight
    ) {
      trace("BAIL: auto off, already simplified, in flight, or storage error");
      awaitingAutoRetry = false;
      notifyStatusChanged();
      return;
    }

    // From here we are committed to the auto path, so report "something is
    // pending" until it is decided one way or the other below. This has to be
    // set here, not only in handlePageChange() — a fresh page load never goes
    // through that function, so without this the panel asks for status during
    // the dwell, is told nothing is happening, and shows "Ready" for the whole
    // run.
    awaitingAutoRetry = true;
    notifyStatusChanged();

    const gen = pageGen;
    const level = clampLevel(stored.simplifyLevel);

    // A cache hit is free and carries none of the risk the dwell exists to
    // guard against (spending a request on a page you're about to leave), so
    // check for one before waiting at all. Only a genuine fresh call needs
    // the dwell.
    chrome.runtime.sendMessage(
      { type: "CACHE_PEEK", url: location.href, level },
      (peek) => {
        trace("CACHE_PEEK responded", {
          peek,
          lastError: chrome.runtime.lastError && chrome.runtime.lastError.message,
          genAtSchedule: gen,
          pageGenNow: pageGen,
        });

        if (gen !== pageGen) {
          trace("BAIL: page changed while peeking");
          awaitingAutoRetry = false;
          notifyStatusChanged();
          return;
        }

        if (!chrome.runtime.lastError && peek && peek.hit) {
          trace("cache HIT -> running immediately, skipping dwell");
          awaitingAutoRetry = false;
          runSimplifyWork(); // re-checks the same cache and applies it instantly
          return;
        }

        trace("cache miss -> scheduling dwell", AUTO_DWELL_MS + "ms");
        dwellTimer = setTimeout(() => {
          dwellTimer = null;
          awaitingAutoRetry = false;

          trace("dwell fired", {
            genAtSchedule: gen,
            pageGenNow: pageGen,
            hidden: document.hidden,
            isSimplified,
            simplifyInFlight,
          });

          if (gen !== pageGen) {
            notifyStatusChanged();
            return trace("BAIL: navigated away during dwell");
          }
          if (document.hidden) {
            notifyStatusChanged();
            return trace("BAIL: tab hidden during dwell");
          }
          if (isSimplified || simplifyInFlight) {
            notifyStatusChanged();
            return trace("BAIL: already simplified/in flight");
          }

          trace("calling runSimplifyWork()");
          runSimplifyWork();
        }, AUTO_DWELL_MS);
      }
    );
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
      failStatus: lastFailStatus,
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
    lastFailStatus = null;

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
  if (!event.persisted) return;
  lastHref = location.href;
  // A bfcache restore resumes this exact JS context rather than injecting a
  // fresh one, so nothing else re-checks Auto/cache status on it. If it was
  // already showing a simplified page when frozen, leave it — otherwise give
  // it the same chance a fresh load would get.
  if (!isSimplified) {
    trace("bfcache restore -> re-checking");
    maybeAutoSimplify();
  }
});

trace("content.js injected", {
  href: location.href,
  readyState: document.readyState,
  hidden: document.hidden,
});
maybeAutoSimplify();
