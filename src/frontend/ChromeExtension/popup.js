
// The popup can't touch the page's DOM directly (it's a separate, isolated
// page) — it just tells the content script already running in the active
// tab to do the work, then reports back whether that succeeded.

document.getElementById("simplifyBtn").addEventListener("click", async () => {
  const resultEl = document.getElementById("result");
  resultEl.textContent = "Working on it...";

  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  chrome.tabs.sendMessage(tab.id, { type: "RUN_SIMPLIFY" }, (response) => {
    if (chrome.runtime.lastError || !response || !response.ok) {
      // A common cause here: the tab was already open before you loaded/reloaded
      // the extension, so the content script was never injected into it — open
      // a fresh tab or refresh the page and try again.
      resultEl.textContent = "Error — check the page's own console (F12 on the page, not the popup).";
      return;
    }
    resultEl.textContent = "Done — page updated.";
  });
});