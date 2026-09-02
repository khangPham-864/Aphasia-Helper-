// Popup UI only. Never fetch the gateway. Sends messages to the content script
// on the active tab for simplify / restore / status.

const iconReady = document.getElementById("iconReady");
const iconSpinner = document.getElementById("iconSpinner");
const iconDone = document.getElementById("iconDone");
const iconError = document.getElementById("iconError");
const statusEl = document.getElementById("status");
const simplifyBtn = document.getElementById("simplifyBtn");
const restoreBtn = document.getElementById("restoreBtn");
const keepSimpleToggle = document.getElementById("keepSimpleToggle");
const keepSimpleValue = document.getElementById("keepSimpleValue");
const pinHint = document.getElementById("pinHint");

const LABEL_MAIN = "Make this page easier";
const LABEL_RETRY = "Try again";
const STATUS_READY = "Ready";
const STATUS_PROCESSING = "Processing...";
const STATUS_DONE = "DONE!";
const STATUS_ERROR = "We couldn’t simplify this page. Try again.";
const STORAGE_KEY = "keepPagesSimple";

let keepPagesSimple = false;
let currentState = "ready";

function showOnlyIcon(visible) {
  iconReady.hidden = visible !== "ready";
  iconSpinner.hidden = visible !== "spinner";
  iconDone.hidden = visible !== "done";
  iconError.hidden = visible !== "error";
}

function renderKeepSimpleToggle() {
  keepSimpleToggle.setAttribute("aria-checked", keepPagesSimple ? "true" : "false");
  keepSimpleValue.textContent = keepPagesSimple ? "On" : "Off";
  keepSimpleToggle.disabled = currentState === "processing";
}

function setState(state, { canRestore = false } = {}) {
  currentState = state;

  if (state === "ready") {
    showOnlyIcon("ready");
    statusEl.textContent = STATUS_READY;
    simplifyBtn.textContent = LABEL_MAIN;
    simplifyBtn.disabled = false;
    restoreBtn.disabled = !canRestore;
    renderKeepSimpleToggle();
    return;
  }

  if (state === "processing") {
    showOnlyIcon("spinner");
    statusEl.textContent = STATUS_PROCESSING;
    simplifyBtn.textContent = LABEL_MAIN;
    simplifyBtn.disabled = true;
    restoreBtn.disabled = true;
    renderKeepSimpleToggle();
    return;
  }

  if (state === "completed") {
    showOnlyIcon("done");
    statusEl.textContent = STATUS_DONE;
    simplifyBtn.textContent = LABEL_MAIN;
    simplifyBtn.disabled = false;
    restoreBtn.disabled = false;
    renderKeepSimpleToggle();
    return;
  }

  if (state === "error") {
    showOnlyIcon("error");
    statusEl.textContent = STATUS_ERROR;
    simplifyBtn.textContent = LABEL_RETRY;
    simplifyBtn.disabled = false;
    restoreBtn.disabled = !canRestore;
    renderKeepSimpleToggle();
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

async function loadKeepPagesSimple() {
  try {
    const result = await chrome.storage.local.get(STORAGE_KEY);
    keepPagesSimple = result[STORAGE_KEY] === true;
  } catch (_err) {
    keepPagesSimple = false;
  }
  renderKeepSimpleToggle();
}

async function setKeepPagesSimple(nextValue) {
  keepPagesSimple = nextValue === true;
  renderKeepSimpleToggle();
  await chrome.storage.local.set({ [STORAGE_KEY]: keepPagesSimple });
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
    const canRestore = Boolean(
      status && (status.simplified || status.canRestore)
    );
    setState("error", { canRestore });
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

  // Restore must not change keepPagesSimple.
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
    setState("completed", { canRestore: true });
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
  runSimplify();
});

restoreBtn.addEventListener("click", () => {
  runRestore();
});

keepSimpleToggle.addEventListener("click", async () => {
  if (currentState === "processing" || keepSimpleToggle.disabled) {
    return;
  }

  const nextValue = !keepPagesSimple;
  await setKeepPagesSimple(nextValue);

  // Turning On on an already-open tab: one manual RUN_SIMPLIFY via the same message.
  if (nextValue) {
    await runSimplify();
  }
});

setState("ready");
loadKeepPagesSimple().then(() => {
  syncFromTab();
  updatePinHint();
});
