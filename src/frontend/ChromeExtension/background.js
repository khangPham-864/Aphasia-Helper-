// background.js (MV3 service worker)
// Makes the actual request to the Python backend. Runs here — not in the
// content script — because the service worker isn't bound by the page's
// CORS/CSP rules, as long as the target origin is in manifest.json's
// host_permissions.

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
