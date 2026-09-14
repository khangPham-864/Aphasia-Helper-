// background.js (MV3 service worker)
// Makes the actual request to the Python backend. Runs here — not in the
// content script — because the service worker isn't bound by the page's
// CORS/CSP rules, as long as the target origin is in manifest.json's
// host_permissions. Also notifies content.js on History API URL changes.

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== "SIMPLIFY_TEXT") return;

  fetch("http://localhost:8080/simplify", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: message.text }),
  })
    .then((res) => res.json())
    .then((data) => sendResponse({ simplified: data.simplified }))
    .catch((err) => {
      console.error("Say It Differently: backend call failed", err);
      sendResponse({ simplified: null });
    });

  return true; // required: keeps the message channel open for the async response
});

// Same-document URL changes (history.pushState / replaceState). The content
// script is not re-injected, so tell it to re-check Auto-Simplify / cache.
chrome.webNavigation.onHistoryStateUpdated.addListener((details) => {
  if (details.frameId !== 0) return;
  chrome.tabs.sendMessage(details.tabId, { type: "PAGE_CHANGED" }, () => {
    void chrome.runtime.lastError;
  });
});
