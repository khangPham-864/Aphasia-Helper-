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

// Model output is untrusted: it is derived from page content, which a hostile
// page can influence. innerHTML will not run <script>, but it does fire inline
// handlers like <img onerror>. Caching makes that worse — a bad response would
// otherwise be replayed from disk on every later visit — so clean the HTML
// before it reaches the DOM, on both the fresh and the cached path.
// This is a deliberately small pass; swap in DOMPurify if it needs to be
// airtight.
const DANGEROUS_TAGS = "script, iframe, object, embed, base";
// U+FFFD is in here because the HTML parser rewrites NUL bytes to it, so a
// "java<NUL>script:" payload arrives as "java<FFFD>script:".
const CONTROL_CHARS = /[\x00-\x1F\x7F�]/g;
const URL_ATTRIBUTES = new Set([
  "href",
  "src",
  "action",
  "formaction",
  "xlink:href",
]);

function isDangerousUrl(value) {
  // Strip control characters first: "java\tscript:" is still a live URL.
  const cleaned = value.replace(CONTROL_CHARS, "").trim().toLowerCase();
  return (
    cleaned.startsWith("javascript:") ||
    cleaned.startsWith("vbscript:") ||
    cleaned.startsWith("data:text/html")
  );
}

function sanitizeHtml(html) {
  // Parsed into a detached document, so nothing loads or runs until we insert.
  const parsed = new DOMParser().parseFromString(html, "text/html");

  parsed.querySelectorAll(DANGEROUS_TAGS).forEach((node) => node.remove());

  parsed.querySelectorAll("*").forEach((element) => {
    for (const attribute of Array.from(element.attributes)) {
      const name = attribute.name.toLowerCase();
      if (name.startsWith("on") || name === "srcdoc") {
        element.removeAttribute(attribute.name);
      } else if (URL_ATTRIBUTES.has(name) && isDangerousUrl(attribute.value)) {
        element.removeAttribute(attribute.name);
      }
    }
  });

  return parsed.body.innerHTML;
}

function applySimplified(html) {
  document.body.innerHTML = sanitizeHtml(html);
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

function runSimplifyWork(sendResponse) {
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
      { type: "SIMPLIFY_TEXT", text: stashOriginal, url: href, level },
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
