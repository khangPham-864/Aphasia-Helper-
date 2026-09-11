// Popup UI only. Never fetch the gateway. Sends messages to the content script
// on the active tab for simplify / restore / status.

const iconReady = document.getElementById("iconReady");
const iconSpinner = document.getElementById("iconSpinner");
const iconDone = document.getElementById("iconDone");
const iconError = document.getElementById("iconError");
const statusEl = document.getElementById("status");
const simplifyBtn = document.getElementById("simplifyBtn");
const pinHint = document.getElementById("pinHint");

const LABEL_MAIN = "Make easy";
const LABEL_RESTORE = "Show original";
const LABEL_RETRY = "Try again";
const STATUS_READY = "Ready";
const STATUS_PROCESSING = "Processing...";
const STATUS_DONE = "DONE!";
const STATUS_ERROR = "We couldn’t simplify this page. Try again.";

let currentState = "ready";

function showOnlyIcon(visible) {
  iconReady.hidden = visible !== "ready";
  iconSpinner.hidden = visible !== "spinner";
  iconDone.hidden = visible !== "done";
  iconError.hidden = visible !== "error";
}

function setState(state) {
  currentState = state;

  if (state === "ready") {
    showOnlyIcon("ready");
    statusEl.textContent = STATUS_READY;
    simplifyBtn.textContent = LABEL_MAIN;
    simplifyBtn.disabled = false;
    simplifyBtn.dataset.mode = "simplify";
    return;
  }

  if (state === "processing") {
    showOnlyIcon("spinner");
    statusEl.textContent = STATUS_PROCESSING;
    simplifyBtn.textContent = LABEL_MAIN;
    simplifyBtn.disabled = true;
    simplifyBtn.dataset.mode = "simplify";
    return;
  }

  if (state === "completed") {
    showOnlyIcon("done");
    statusEl.textContent = STATUS_DONE;
    simplifyBtn.textContent = LABEL_RESTORE;
    simplifyBtn.disabled = false;
    simplifyBtn.dataset.mode = "restore";
    return;
  }

  if (state === "error") {
    showOnlyIcon("error");
    statusEl.textContent = STATUS_ERROR;
    simplifyBtn.textContent = LABEL_RETRY;
    simplifyBtn.disabled = false;
    simplifyBtn.dataset.mode = "simplify";
  }
}

async function getActiveTab() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  return tab;
}

function sendToTab(tabId, message) {
  return new Promise((resolve) => {
    chrome.tabs.sendMessage(tabId, message, (response) => {
      if (chrome.runtime.lastError) {
        resolve(null);
        return;
      }
      resolve(response || null);
    });
  });
}

async function runSimplify() {
  setState("processing");

  const tab = await getActiveTab();
  if (!tab || tab.id == null) {
    setState("error");
    return;
  }

  const response = await sendToTab(tab.id, { type: "RUN_SIMPLIFY" });
  if (!response || !response.ok) {
    const status = await sendToTab(tab.id, { type: "GET_STATUS" });
    if (status && (status.simplified || status.canRestore)) {
      setState("completed");
      return;
    }
    setState("error");
    return;
  }

  setState("completed");
}

async function runRestore() {
  const tab = await getActiveTab();
  if (!tab || tab.id == null) {
    return;
  }

  const response = await sendToTab(tab.id, { type: "RESTORE_ORIGINAL" });
  if (!response || !response.ok) {
    return;
  }

  setState("ready");
}

async function syncFromTab() {
  const tab = await getActiveTab();
  if (!tab || tab.id == null) {
    setState("ready");
    return;
  }

  const status = await sendToTab(tab.id, { type: "GET_STATUS" });
  if (!status || !status.ok) {
    setState("ready");
    return;
  }

  if (status.processing) {
    setState("processing");
    return;
  }

  if (status.simplified || status.canRestore) {
    setState("completed");
    return;
  }

  setState("ready");
}

async function updatePinHint() {
  pinHint.hidden = true;
  try {
    if (!chrome.action || typeof chrome.action.getUserSettings !== "function") {
      return;
    }
    const settings = await chrome.action.getUserSettings();
    if (!settings.isOnToolbar) {
      pinHint.hidden = false;
    }
  } catch (_err) {
    pinHint.hidden = true;
  }
}

simplifyBtn.addEventListener("click", () => {
  if (currentState === "processing" || simplifyBtn.disabled) return;
  if (currentState === "completed") {
    runRestore();
    return;
  }
  runSimplify();
});

setState("ready");
syncFromTab();
updatePinHint();
