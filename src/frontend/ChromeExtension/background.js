// background.js (MV3 service worker)
// Makes the actual request to the Python backend. Runs here — not in the
// content script — because the service worker isn't bound by the page's
// CORS/CSP rules, as long as the target origin is in manifest.json's
// host_permissions. Also notifies content.js on History API URL changes.
//
// The simplified-page cache also lives here, and it has to. A content
// script's indexedDB belongs to the *host page's* origin, so a cache opened
// from content.js would be written into each website's own database — split
// per site, and readable by that site's own scripts. Opened from the service
// worker it belongs to chrome-extension://<id>, which no web page can reach.

const SIMPLIFY_URL = "http://localhost:8080/simplify";

// ---------------------------------------------------------------------------
// Cache
// ---------------------------------------------------------------------------

const DB_NAME = "aphasia-cache";
const DB_VERSION = 1;
const STORE = "pages";

// A simplified page measures ~31 KB in tests/evidence, so 100 entries is
// roughly 3 MB. The cap is about staleness and tidiness, not disk space.
const CACHE_LIMIT = 100;
const MAX_AGE_MS = 14 * 24 * 60 * 60 * 1000;

// Largest body HTML (in characters) sent to the backend unless the user turns
// on "Allow big pages" in Settings. The test pages in tests/evidence are all
// under ~140 KB; a long Wikipedia article's body can be 1 MB+, which burns a
// lot of tokens and often blows past the model's output limit anyway.
const MAX_PAGE_CHARS = 250000;

let dbPromise = null;

function openDb() {
  if (dbPromise) return dbPromise;

  dbPromise = new Promise((resolve, reject) => {
    const open = indexedDB.open(DB_NAME, DB_VERSION);

    open.onupgradeneeded = () => {
      const db = open.result;
      if (db.objectStoreNames.contains(STORE)) return;
      // Composite key: one record per page per simplification level.
      const pages = db.createObjectStore(STORE, { keyPath: ["href", "level"] });
      pages.createIndex("bySavedAt", "savedAt");
    };

    open.onsuccess = () => resolve(open.result);
    open.onerror = () => reject(open.error);
  });

  return dbPromise;
}

function request(req) {
  return new Promise((resolve, reject) => {
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
}

// An IndexedDB transaction auto-commits once its requests drain, so never hold
// one across an await. Every helper below opens its own and uses it straight
// away.
function store(db, mode) {
  return db.transaction(STORE, mode).objectStore(STORE);
}

function clampLevel(value) {
  const n = Number(value);
  if (n === 1 || n === 2 || n === 3) return n;
  return 2;
}

// Returns null for anything that should not be cached at all.
function cacheUrl(rawUrl) {
  if (!rawUrl) return null;
  try {
    const url = new URL(rawUrl);
    if (url.protocol !== "http:" && url.protocol !== "https:") return null;
    url.hash = "";
    return url.href;
  } catch (_err) {
    return null;
  }
}

// Caching applies to every simplify — manual clicks, Refresh, and automatic
// runs alike — gated only by the popup's Save pages toggle. Auto-Simplify
// controls whether a page is simplified automatically, not whether the
// result is cached.
async function cacheEnabled() {
  try {
    const stored = await chrome.storage.local.get({ cachePages: true });
    return Boolean(stored.cachePages);
  } catch (_err) {
    return false;
  }
}

async function largePagesAllowed() {
  try {
    const stored = await chrome.storage.local.get({ allowLargePages: false });
    return Boolean(stored.allowLargePages);
  } catch (_err) {
    return false;
  }
}

async function cacheGet(href, level) {
  const db = await openDb();
  const entry = await request(store(db, "readonly").get([href, level]));
  if (!entry) return null;

  if (Date.now() - entry.savedAt > MAX_AGE_MS) {
    await cacheDelete(href);
    return null;
  }

  return entry.simplified;
}

async function cachePut(href, level, simplified) {
  const db = await openDb();
  await request(
    store(db, "readwrite").put({ href, level, simplified, savedAt: Date.now() })
  );
  await evictOverflow(db);
}

async function cacheDelete(href) {
  const db = await openDb();
  // Keys are [href, level] and array keys sort element-wise, with an empty
  // array after any number — so this range covers every level for one page.
  const range = IDBKeyRange.bound([href], [href, []]);
  await request(store(db, "readwrite").delete(range));
}

async function cacheClear() {
  const db = await openDb();
  await request(store(db, "readwrite").clear());
}

async function evictOverflow(db) {
  const total = await request(store(db, "readonly").count());
  let excess = total - CACHE_LIMIT;
  if (excess <= 0) return;

  // Oldest first. Eviction is by write time, not last read — see README.
  const cursorReq = store(db, "readwrite").index("bySavedAt").openCursor();
  await new Promise((resolve, reject) => {
    cursorReq.onsuccess = () => {
      const cursor = cursorReq.result;
      if (!cursor || excess <= 0) {
        resolve();
        return;
      }
      cursor.delete();
      excess -= 1;
      cursor.continue();
    };
    cursorReq.onerror = () => reject(cursorReq.error);
  });
}

// Stale medical or appointment content read as current is a real hazard for
// this audience, so drop expired entries whenever the worker wakes up.
async function sweepExpired() {
  const db = await openDb();
  const cutoff = Date.now() - MAX_AGE_MS;
  const cursorReq = store(db, "readwrite")
    .index("bySavedAt")
    .openCursor(IDBKeyRange.upperBound(cutoff));

  await new Promise((resolve, reject) => {
    cursorReq.onsuccess = () => {
      const cursor = cursorReq.result;
      if (!cursor) {
        resolve();
        return;
      }
      cursor.delete();
      cursor.continue();
    };
    cursorReq.onerror = () => reject(cursorReq.error);
  });
}

// ---------------------------------------------------------------------------
// Block list
// ---------------------------------------------------------------------------

// Web apps whose page is built and rebuilt by script: email, live documents,
// chat, maps. Replacing their body breaks the app, the snapshot is stale
// within seconds, and the HTML is mostly UI scaffolding, so a request is
// wasted tokens. A host matches itself and any subdomain. With `paths`, only
// URLs whose path starts with one of them are blocked.
const BLOCKED_SITES = [
  // Google
  { host: "mail.google.com" },
  { host: "docs.google.com" }, // Docs, Sheets, Slides, Forms
  { host: "drive.google.com" },
  { host: "calendar.google.com" },
  { host: "meet.google.com" },
  { host: "chat.google.com" },
  { host: "keep.google.com" },
  { host: "maps.google.com" },
  { host: "google.com", paths: ["/maps"] },
  // Microsoft
  { host: "outlook.live.com" },
  { host: "outlook.office.com" },
  { host: "outlook.office365.com" },
  { host: "teams.microsoft.com" },
  { host: "teams.live.com" },
  { host: "onedrive.live.com" },
  { host: "sharepoint.com" },
  { host: "office.com" },
  // Other email
  { host: "mail.yahoo.com" },
  { host: "mail.proton.me" },
  // Chat
  { host: "web.whatsapp.com" },
  { host: "messenger.com" },
  { host: "web.telegram.org" },
  { host: "app.slack.com" },
  { host: "discord.com", paths: ["/channels"] },
  // Editors and design tools
  { host: "notion.so" },
  { host: "figma.com", paths: ["/file", "/design", "/board"] },
  { host: "canva.com", paths: ["/design"] },
];

function isBlockedSite(rawUrl) {
  let url;
  try {
    url = new URL(rawUrl);
  } catch (_err) {
    return false;
  }
  const hostname = url.hostname.toLowerCase();

  return BLOCKED_SITES.some(({ host, paths }) => {
    if (hostname !== host && !hostname.endsWith("." + host)) return false;
    if (!paths) return true;
    return paths.some(
      (p) => url.pathname === p || url.pathname.startsWith(p + "/")
    );
  });
}

// ---------------------------------------------------------------------------
// Simplify
// ---------------------------------------------------------------------------

async function handleSimplify(message) {
  const level = clampLevel(message.level);
  const provider = message.provider || "gemini";
  const href = cacheUrl(message.url);
  const useCache = href !== null && (await cacheEnabled());
  const force = Boolean(message.force);

  // Checked before the cache too: nothing for these sites should be stored
  // or reapplied, and no request is made.
  if (isBlockedSite(message.url)) {
    return { simplified: null, status: "blocked" };
  }

  // first check if the page is in the cache, unless the caller (Refresh)
  // explicitly asked to skip straight to the backend
  if (useCache && !force) {
    try {
      const hit = await cacheGet(href, level);
      if (hit) return { simplified: hit, cached: true };
    } catch (err) {
      console.warn("Aphasia Helper: cache read failed", err);
    }
  }

  // a cache hit above is free, so the size limit only guards a fresh call
  const size = message.text ? message.text.length : 0;
  if (size > MAX_PAGE_CHARS && !(await largePagesAllowed())) {
    console.warn(
      "Aphasia Helper: page too large to simplify",
      size + " chars (limit " + MAX_PAGE_CHARS + ")"
    );
    return { simplified: null, status: "too_large" };
  }

  // if not then call the backend to simplify
  let res;
  try {
    res = await fetch(SIMPLIFY_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: message.text, level, provider }),
    });
  } catch (err) {
    console.error("Aphasia Helper: backend call failed", err);
    return { simplified: null, status: 0 };
  }

  if (!res.ok) {
    console.error(
      "Aphasia Helper: backend call failed",
      "Gateway returned HTTP " + res.status
    );
    return { simplified: null, status: res.status };
  }

  const data = await res.json();
  if (!data || !data.simplified) return { simplified: null, status: 500 };

  // once simplified put it into the cache
  if (useCache) {
    try {
      await cachePut(href, level, data.simplified);
    } catch (err) {
      console.warn("Aphasia Helper: cache write failed", err);
    }
  }

  return { simplified: data.simplified, cached: false };
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type === "SIMPLIFY_TEXT") {
    handleSimplify(message)
      .then(sendResponse)
      .catch((err) => {
        console.error("Aphasia Helper: backend call failed", err);
        sendResponse({ simplified: null, status: 500 });
      });
    return true; // required: keeps the message channel open for the async response
  }

  if (message.type === "CACHE_PEEK") {
    // Read-only lookup for content.js's dwell timer: is this href+level
    // already cached? A hit costs nothing and carries none of the risk the
    // dwell exists to guard against, so it should short-circuit the wait
    // rather than pause 1.5s for a result that's already sitting on disk.
    (async () => {
      const level = clampLevel(message.level);
      const href = cacheUrl(message.url);
      if (href === null || !(await cacheEnabled())) {
        sendResponse({ hit: false });
        return;
      }
      try {
        const hit = await cacheGet(href, level);
        sendResponse({ hit: Boolean(hit) });
      } catch (err) {
        console.warn("Aphasia Helper: cache peek failed", err);
        sendResponse({ hit: false });
      }
    })();
    return true;
  }

  if (message.type === "CACHE_DELETE") {
    const href = cacheUrl(message.url);
    const work = href ? cacheDelete(href) : Promise.resolve();
    work
      .catch((err) => console.warn("Aphasia Helper: cache delete failed", err))
      .finally(() => sendResponse({ ok: true }));
    return true;
  }

  if (message.type === "CACHE_CLEAR") {
    cacheClear()
      .catch((err) => console.warn("Aphasia Helper: cache clear failed", err))
      .finally(() => sendResponse({ ok: true }));
    return true;
  }

  return undefined;
});

// Same-document URL changes (history.pushState / replaceState). The content
// script is not re-injected, so tell it to re-check Auto-Simplify.
chrome.webNavigation.onHistoryStateUpdated.addListener((details) => {
  if (details.frameId !== 0) return;
  chrome.tabs.sendMessage(details.tabId, { type: "PAGE_CHANGED" }, () => {
    void chrome.runtime.lastError;
  });
});

sweepExpired().catch((err) => {
  console.warn("Aphasia Helper: cache sweep failed", err);
});

chrome.sidePanel
  .setPanelBehavior({ openPanelOnActionClick: true })
  .catch((error) => console.error(error));
