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

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== "RUN_SIMPLIFY") return;

  const original = document.body.innerHTML;

  chrome.runtime.sendMessage({ type: "SIMPLIFY_TEXT", text: original }, (response) => {
    if (chrome.runtime.lastError || !response || !response.simplified) {
      console.error("Say It Differently: simplify failed", chrome.runtime.lastError);
      sendResponse({ ok: false });
      return;
    }

    // Stash the original in case you want an "undo" button later — replacing
    // body.innerHTML wholesale also removes any JS event listeners the
    // original page had attached, which is expected but worth knowing.
    document.documentElement.dataset.sidOriginalBody = original;
    document.body.innerHTML = response.simplified;
    sendResponse({ ok: true });
  });

  return true; // keep the message channel open for the async response
});
