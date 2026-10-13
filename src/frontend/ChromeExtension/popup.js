// Popup UI only. Never fetch the gateway. Sends messages to the content script
// on the active tab for simplify / restore / status.

const mainView = document.getElementById("mainView");
const settingsView = document.getElementById("settingsView");
const settingsBtnTopLeft = document.getElementById("settingsBtnTopLeft");
const backBtn = document.getElementById("backBtn");

const iconReady = document.getElementById("iconReady");
const iconSpinner = document.getElementById("iconSpinner");
const iconDone = document.getElementById("iconDone");
const iconError = document.getElementById("iconError");
const statusEl = document.getElementById("status");
const simplifyBtn = document.getElementById("simplifyBtn");
const refreshBtn = document.getElementById("refreshBtn");
const pinHint = document.getElementById("pinHint");
const levelSlider = document.getElementById("levelSlider");
const autoSimplifyToggle = document.getElementById("autoSimplifyToggle");
const autoSimplifyValue = document.getElementById("autoSimplifyValue");
const cachePagesToggle = document.getElementById("cachePagesToggle");
const cachePagesValue = document.getElementById("cachePagesValue");
const providerSelect = document.getElementById("providerSelect");
const largePagesToggle = document.getElementById("largePagesToggle");
const largePagesValue = document.getElementById("largePagesValue");

const tokenBalance = document.getElementById("tokenBalance");
const addTokenBtn = document.getElementById("addTokenBtn");
const modalOverlay = document.getElementById("modalOverlay");
const planModal = document.getElementById("planModal");
const checkoutModal = document.getElementById("checkoutModal");
const loadingModal = document.getElementById("loadingModal");
const successModal = document.getElementById("successModal");
const closePlanBtn = document.getElementById("closePlanBtn");
const closeCheckoutBtn = document.getElementById("closeCheckoutBtn");
const checkoutSummary = document.getElementById("checkoutSummary");
const payBtn = document.getElementById("payBtn");
const planBtns = document.querySelectorAll(".plan-btn");

const LABEL_MAIN = "Make easy";
const LABEL_MAIN_TIP = "Make this page easy to read";
const LABEL_RESTORE = "Show original";
const LABEL_RESTORE_TIP = "Show the original page before it was made easy";
const LABEL_RETRY = "Try again";
const LABEL_RETRY_TIP = "Try again to make this page easy to read";
const STATUS_READY = "Ready";
const STATUS_PROCESSING = "Processing...";
const STATUS_DONE = "DONE!";
const STATUS_SERVER = "Cannot connect. Try later.";
const STATUS_LLM = "Cannot make words easier. Try later.";
const STATUS_PAGE = "Cannot read this page. Open another page.";
const STATUS_TOO_LARGE = "This page is too big. You can allow big pages in Settings.";
const STATUS_BLOCKED = "This app cannot be made easy. Try a normal web page.";

function messageForFailure(code) {
  if (code === "page") return STATUS_PAGE;
  if (code === "too_large") return STATUS_TOO_LARGE;
  if (code === "blocked") return STATUS_BLOCKED;
  if (code === 0 || code === 502) return STATUS_SERVER;
  return STATUS_LLM;
}

let userTokens = 5; 
let selectedPlanTokens = 0;
let llmProvider = "gemini"; 
let currentState = "ready";
let autoSimplify = false;
let simplifyLevel = 2;
let cachePages = true;
let allowLargePages = false;
let processingWatchGen = 0;

function clampLevel(value) {
  const n = Number(value);
  if (n === 1 || n === 2 || n === 3) return n;
  return 2;
}

function showOnlyIcon(visible) {
  iconReady.hidden = visible !== "ready";
  iconSpinner.hidden = visible !== "spinner";
  iconDone.hidden = visible !== "done";
  iconError.hidden = visible !== "error";
}

function setRefreshVisible(visible) {
  if (!refreshBtn) return;
  refreshBtn.hidden = !visible;
  refreshBtn.disabled = !visible;
}

function setPrefsDisabled(disabled) {
  if (levelSlider) levelSlider.disabled = disabled;
  if (autoSimplifyToggle) autoSimplifyToggle.disabled = disabled;
  if (cachePagesToggle) cachePagesToggle.disabled = disabled;
}

function renderAutoSimplify() {
  if (autoSimplifyValue) {
    autoSimplifyValue.textContent = autoSimplify ? "On" : "Off";
  }
  if (autoSimplifyToggle) {
    autoSimplifyToggle.setAttribute("aria-checked", autoSimplify ? "true" : "false");
  }
}

function renderCachePages() {
  if (cachePagesValue) {
    cachePagesValue.textContent = cachePages ? "On" : "Off";
  }
  if (cachePagesToggle) {
    cachePagesToggle.setAttribute("aria-checked", cachePages ? "true" : "false");
  }
}

function renderLargePages() {
  if (largePagesValue) {
    largePagesValue.textContent = allowLargePages ? "On" : "Off";
  }
  if (largePagesToggle) {
    largePagesToggle.setAttribute("aria-checked", allowLargePages ? "true" : "false");
  }
}

function renderLevel() {
  if (levelSlider) levelSlider.value = String(simplifyLevel);
}

function setState(state, code) {
  currentState = state;

  if (state === "ready") {
    showOnlyIcon("ready");
    statusEl.textContent = STATUS_READY;
    simplifyBtn.textContent = LABEL_MAIN;
    simplifyBtn.dataset.tip = LABEL_MAIN_TIP;
    simplifyBtn.disabled = false;
    simplifyBtn.dataset.mode = "simplify";
    setPrefsDisabled(false);
    setRefreshVisible(false);
    return;
  }

  if (state === "processing") {
    showOnlyIcon("spinner");
    statusEl.textContent = STATUS_PROCESSING;
    simplifyBtn.textContent = LABEL_MAIN;
    simplifyBtn.dataset.tip = LABEL_MAIN_TIP;
    simplifyBtn.disabled = true;
    simplifyBtn.dataset.mode = "simplify";
    setPrefsDisabled(true);
    setRefreshVisible(false);
    return;
  }

  if (state === "completed") {
    showOnlyIcon("done");
    statusEl.textContent = STATUS_DONE;
    simplifyBtn.textContent = LABEL_RESTORE;
    simplifyBtn.dataset.tip = LABEL_RESTORE_TIP;
    simplifyBtn.disabled = false;
    simplifyBtn.dataset.mode = "restore";
    setPrefsDisabled(false);
    setRefreshVisible(true);
    return;
  }

  if (state === "error") {
    showOnlyIcon("error");
    statusEl.textContent = messageForFailure(code);
    simplifyBtn.textContent = LABEL_RETRY;
    simplifyBtn.dataset.tip = LABEL_RETRY_TIP;
    simplifyBtn.disabled = false;
    simplifyBtn.dataset.mode = "simplify";
    setPrefsDisabled(false);
    setRefreshVisible(false);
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

function renderTokens() {
  if (tokenBalance) {
    tokenBalance.textContent = `💎 ${userTokens}`;
  }
}

async function loadPrefs() {
  if (!chrome.storage || !chrome.storage.local) {
    renderAutoSimplify();
    renderCachePages();
    renderLargePages();
    renderLevel();
    renderTokens();
    return;
  }

  const stored = await chrome.storage.local.get({
    autoSimplify: false,
    simplifyLevel: 2,
    cachePages: true,
    allowLargePages: false,
    llmProvider: "gemini",
    userTokens: 5 
  });
  autoSimplify = Boolean(stored.autoSimplify);
  simplifyLevel = clampLevel(stored.simplifyLevel);
  cachePages = Boolean(stored.cachePages);
  allowLargePages = Boolean(stored.allowLargePages);
  llmProvider = stored.llmProvider;
  userTokens = Number(stored.userTokens);
  
  if (providerSelect) providerSelect.value = llmProvider;
  
  renderAutoSimplify();
  renderCachePages();
  renderLargePages();
  renderLevel();
  renderTokens();
}

async function saveAutoSimplify(value) {
  autoSimplify = Boolean(value);
  renderAutoSimplify();
  if (!chrome.storage || !chrome.storage.local) return;
  await chrome.storage.local.set({ autoSimplify });
}

async function saveCachePages(value) {
  cachePages = Boolean(value);
  renderCachePages();
  if (!chrome.storage || !chrome.storage.local) return;
  await chrome.storage.local.set({ cachePages });
  // Turning it Off only stops reads and writes (background.js checks
  // cachePages). Saved pages are kept, so turning it back On restores them.
}

async function saveLargePages(value) {
  allowLargePages = Boolean(value);
  renderLargePages();
  if (!chrome.storage || !chrome.storage.local) return;
  await chrome.storage.local.set({ allowLargePages });
  // background.js reads this on every simplify, so no message is needed.
}

async function saveSimplifyLevel(value) {
  simplifyLevel = clampLevel(value);
  renderLevel();
  if (!chrome.storage || !chrome.storage.local) return;
  await chrome.storage.local.set({ simplifyLevel });
}

async function watchProcessing() {
  const gen = ++processingWatchGen;

  async function tick() {
    if (gen !== processingWatchGen || currentState !== "processing") return;

    const tab = await getActiveTab();
    if (gen !== processingWatchGen || currentState !== "processing") return;
    if (!tab || tab.id == null) {
      setState("error", "page");
      return;
    }

    const status = await sendToTab(tab.id, { type: "GET_STATUS" });
    if (gen !== processingWatchGen || currentState !== "processing") return;

    if (!status || !status.ok) {
      setState("error", "page");
      return;
    }

    if (status.processing || status.retrying) {
      setTimeout(tick, 400);
      return;
    }

    if (status.simplified || status.canRestore) {
      setState("completed");
      return;
    }

    if (status.failed) {
      setState("error", status.failStatus);
      return;
    }

    setState("error");
  }

  tick();
}

// messageType lets Refresh reuse this whole flow (processing state, the
// busy/stale race handling, the status fallback) while asking content.js for
// a forced re-simplify instead of the normal cache-aware one.
async function runSimplify(messageType = "RUN_SIMPLIFY") {
  setState("processing");

  const tab = await getActiveTab();
  if (!tab || tab.id == null) {
    setState("error", "page");
    return;
  }

  const response = await sendToTab(tab.id, { type: messageType });
  if (response && response.ok) {
    setState("completed");
    return;
  }

  if (response && (response.reason === "busy" || response.reason === "stale")) {
    watchProcessing();
    return;
  }

  if (response && response.reason === "failed") {
    setState("error", response.status);
    return;
  }

  if (!response) {
    setState("error", "page");
    return;
  }

  const status = await sendToTab(tab.id, { type: "GET_STATUS" });
  if (status && (status.simplified || status.canRestore)) {
    setState("completed");
    return;
  }
  if (status && (status.processing || status.retrying)) {
    watchProcessing();
    return;
  }
  if (status && status.failed) {
    setState("error", status.failStatus);
    return;
  }
  setState("error");
}

function runRefresh() {
  return runSimplify("REFRESH_SIMPLIFY");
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

  if (status.processing || status.retrying) {
    setState("processing");
    watchProcessing();
    return;
  }

  if (status.simplified || status.canRestore) {
    setState("completed");
    return;
  }

  if (status.failed) {
    setState("error", status.failStatus);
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

// ----------------------------------------
// logic for switching between main view and settings view, and handling model selection changes
// ----------------------------------------

// click settings button to show settings view
if (settingsBtnTopLeft) {
  settingsBtnTopLeft.addEventListener("click", () => {
    mainView.hidden = true;
    settingsBtnTopLeft.hidden = true; 
    settingsView.hidden = false;
  });
}

// click back button to return to main view
if (backBtn) {
  backBtn.addEventListener("click", () => {
    settingsView.hidden = true;
    mainView.hidden = false;
    settingsBtnTopLeft.hidden = false;
  });
}

// listen for model selection change
if (providerSelect) {
  providerSelect.addEventListener("change", async (e) => {
    llmProvider = e.target.value;
    if (chrome.storage && chrome.storage.local) {
      await chrome.storage.local.set({ llmProvider });
      // The cache is keyed by href + level only, so it is shared across
      // providers and is not cleared when the model changes.
    }
  });
}

simplifyBtn.addEventListener("click", () => {
  if (currentState === "processing" || simplifyBtn.disabled) return;
  if (currentState === "completed") {
    runRestore();
    return;
  }
  runSimplify();
});

if (refreshBtn) {
  refreshBtn.addEventListener("click", () => {
    if (currentState !== "completed" || refreshBtn.disabled) return;
    runRefresh();
  });
}

if (autoSimplifyToggle) {
  autoSimplifyToggle.addEventListener("click", async () => {
    if (currentState === "processing" || autoSimplifyToggle.disabled) return;
    const next = !autoSimplify;
    await saveAutoSimplify(next);
    if (next) {
      runSimplify();
    }
  });
}

if (cachePagesToggle) {
  cachePagesToggle.addEventListener("click", () => {
    if (currentState === "processing" || cachePagesToggle.disabled) return;
    saveCachePages(!cachePages);
  });
}

if (largePagesToggle) {
  largePagesToggle.addEventListener("click", () => {
    saveLargePages(!allowLargePages);
  });
}

if (levelSlider) {
  levelSlider.addEventListener("input", () => {
    if (currentState === "processing" || levelSlider.disabled) return;
    saveSimplifyLevel(levelSlider.value);
  });

  levelSlider.addEventListener("change", () => {
    if (currentState === "processing" || levelSlider.disabled) return;
    saveSimplifyLevel(levelSlider.value);
    if (autoSimplify && currentState === "completed") {
      runSimplify();
    }
  });
}

setState("ready");
loadPrefs().then(() => {
  syncFromTab();
});
updatePinHint();

// Kill any in-flight watchProcessing() loop before re-reading status.
// Otherwise a 400ms poll from the previous page can still land after
// navigation and treat "no content script" as an error.
function resyncFromTab() {
  processingWatchGen += 1;
  syncFromTab();
}

// The side panel stays mounted across tab switches and navigations — unlike
// the old popup, which was destroyed and recreated every time it opened, so
// a fresh syncFromTab() on load was enough. Nothing else re-checks status on
// its own, so without these listeners the panel just keeps showing whatever
// tab happened to be active when it first loaded.
if (chrome.tabs && chrome.tabs.onActivated) {
  chrome.tabs.onActivated.addListener(() => {
    resyncFromTab();
  });
}

if (chrome.tabs && chrome.tabs.onUpdated) {
  chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
    if (!tab.active || changeInfo.status !== "complete") return;
    resyncFromTab();
  });
}

// content.js pushes this whenever its state changes. Needed because a tab can
// start simplifying on its own (Auto) after the panel has already synced and
// been told nothing was happening — polling alone never catches that, since
// watchProcessing() only runs once the panel already believes work is underway.
if (chrome.runtime && chrome.runtime.onMessage) {
  chrome.runtime.onMessage.addListener((message) => {
    if (message && message.type === "STATUS_CHANGED") {
      resyncFromTab();
    }
  });
}

// ----------------------------------------
// Token Mock Payment Workflow 
// ----------------------------------------
function hideAllModals() {
  if (planModal) planModal.hidden = true;
  if (checkoutModal) checkoutModal.hidden = true;
  if (loadingModal) loadingModal.hidden = true;
  if (successModal) successModal.hidden = true;
}

if (addTokenBtn) {
  addTokenBtn.addEventListener("click", () => {
    hideAllModals();
    modalOverlay.hidden = false;
    planModal.hidden = false;
  });
}

if (closePlanBtn) {
  closePlanBtn.addEventListener("click", () => {
    modalOverlay.hidden = true;
  });
}

if (closeCheckoutBtn) {
  closeCheckoutBtn.addEventListener("click", () => {
    modalOverlay.hidden = true;
  });
}

// user selects a purchase plan
planBtns.forEach(btn => {
  btn.addEventListener("click", () => {
    const tokens = parseInt(btn.getAttribute("data-tokens"), 10);
    const price = btn.getAttribute("data-price");
    selectedPlanTokens = tokens;
    
    if (checkoutSummary) {
      checkoutSummary.innerHTML = `You are getting:<br><strong>💎 ${tokens} Tokens</strong><br>for $${price}`;
    }
    
    hideAllModals();
    checkoutModal.hidden = false;
  });
});

// user confirms the purchase, simulating a payment process and updating the token balance
if (payBtn) {
  payBtn.addEventListener("click", () => {
    hideAllModals();
    loadingModal.hidden = false;
    
    // simulate a 1.5s delay for "processing" the payment
    setTimeout(async () => {
      // Update the user's token balance
      userTokens += selectedPlanTokens;
      renderTokens();
      
      if (chrome.storage && chrome.storage.local) {
        await chrome.storage.local.set({ userTokens });
      }
      
      hideAllModals();
      successModal.hidden = false;
      
      setTimeout(() => {
        modalOverlay.hidden = true;
      }, 1500);
      
    }, 1500); //
  });
}
