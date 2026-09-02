// content.js
// Injected into every page (see manifest.json content_scripts). Sits idle
// until the popup tells it to run, then grabs the page's body content, asks
// the background worker to simplify it, and replaces the page in place.
//
// Grabbing document.body.innerHTML (not the whole outerHTML) keeps <head>
// intact — page charset, viewport, and stylesheets survive. Note this is
// still the whole body as one blob; a real page can be large enough to be
// slow or hit the model's limits. Epic 2 (proper content extraction — main
// content only, skip nav/ads) is what actually fixes that; treat this as a
// working end-to-end path to build on, not the final version.

let simplifyInFlight = false;

function isUnsupportedProtocol() {
  const protocol = location.protocol;
  return (
    protocol === "chrome:" ||
    protocol === "edge:" ||
    protocol === "about:" ||
    protocol === "moz-extension:"
  );
}

function runSimplifyWork(sendResponse) {
  if (simplifyInFlight) {
    if (sendResponse) sendResponse({ ok: false });
    return;
  }

  simplifyInFlight = true;
  // Keep the first original for restore if the user simplifies again.
  const stashOriginal =
    document.documentElement.dataset.sidOriginalBody || document.body.innerHTML;
  const textToSend = document.body.innerHTML;

  chrome.runtime.sendMessage({ type: "SIMPLIFY_TEXT", text: textToSend }, (response) => {
    simplifyInFlight = false;

    if (chrome.runtime.lastError || !response || !response.simplified) {
      if (sendResponse) sendResponse({ ok: false });
      return;
    }

    // One-level undo for the current tab only. Not chrome.storage; not a stack.
    document.documentElement.dataset.sidOriginalBody = stashOriginal;
    document.documentElement.dataset.sidSimplified = "1";
    document.body.innerHTML = response.simplified;
    if (sendResponse) sendResponse({ ok: true });
  });
}

function maybeAutoSimplify() {
  if (isUnsupportedProtocol()) return;
  if (document.documentElement.dataset.sidSimplified === "1") return;
  if (simplifyInFlight) return;

  chrome.storage.local.get("keepPagesSimple", (result) => {
    if (chrome.runtime.lastError || result.keepPagesSimple !== true) {
      return;
    }
    runSimplifyWork(null);
  });
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type === "GET_STATUS") {
    sendResponse({
      ok: true,
      processing: simplifyInFlight,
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
    sendResponse({ ok: true });
    return;
  }

  if (message.type !== "RUN_SIMPLIFY") return;

  runSimplifyWork(sendResponse);
  return true; // keep the message channel open for the async response
});

maybeAutoSimplify();
