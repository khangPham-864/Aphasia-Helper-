// Loads the real background.js into a sandbox with fake Chrome APIs,
// a fake IndexedDB and a fake fetch, so it can be tested in Node.
// No browser, no backend and no API key are needed.

import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { fileURLToPath } from "node:url";
import { IDBFactory, IDBKeyRange } from "fake-indexeddb";

const HERE = path.dirname(fileURLToPath(import.meta.url));
export const EXTENSION_DIR = path.resolve(HERE, "../../../src/frontend/ChromeExtension");
const BACKGROUND_JS = path.join(EXTENSION_DIR, "background.js");

export const DAY_MS = 24 * 60 * 60 * 1000;

// Objects created inside the sandbox have a different prototype,
// so convert them to plain objects before comparing.
export const plain = (value) => (value === undefined ? undefined : JSON.parse(JSON.stringify(value)));

export function okResponse(simplified = "<p>easy</p>") {
  return { ok: true, status: 200, json: async () => ({ simplified }) };
}

export function errorResponse(status) {
  return { ok: false, status, json: async () => ({ detail: "error" }) };
}

export async function loadBackground({ storage = {}, respond = () => okResponse() } = {}) {
  const prefs = { ...storage };
  const fetchCalls = [];
  const sentToTabs = [];
  const logs = [];
  const listeners = {};

  const chrome = {
    storage: {
      local: {
        // Same behaviour as Chrome: return saved values, else the defaults given.
        async get(defaults) {
          const result = { ...defaults };
          for (const key of Object.keys(defaults)) {
            if (key in prefs) result[key] = prefs[key];
          }
          return result;
        },
      },
    },
    runtime: {
      lastError: undefined,
      onMessage: { addListener: (fn) => (listeners.message = fn) },
    },
    webNavigation: {
      onHistoryStateUpdated: { addListener: (fn) => (listeners.history = fn) },
    },
    tabs: {
      sendMessage: (tabId, message, callback) => {
        sentToTabs.push({ tabId, message });
        if (callback) callback();
      },
    },
    sidePanel: { setPanelBehavior: async () => {} },
  };

  async function fetch(url, options) {
    fetchCalls.push({ url, options, body: JSON.parse(options.body) });
    return respond(url, options);
  }

  const quietConsole = {
    log: (...a) => logs.push(a),
    warn: (...a) => logs.push(a),
    error: (...a) => logs.push(a),
  };

  const context = vm.createContext({
    chrome,
    fetch,
    console: quietConsole,
    indexedDB: new IDBFactory(), // a fresh, empty database for every load
    IDBKeyRange,
    URL,
    Date,
    Promise,
    setTimeout,
    clearTimeout,
  });

  vm.runInContext(fs.readFileSync(BACKGROUND_JS, "utf8"), context, { filename: BACKGROUND_JS });

  // background.js sweeps expired entries on start-up; let that finish.
  await context.openDb();

  // Send a runtime message the way content.js or the side panel would.
  function send(message) {
    return new Promise((resolve) => {
      const keepOpen = listeners.message(message, {}, resolve);
      if (keepOpen !== true) resolve(undefined);
    });
  }

  async function putEntry(entry) {
    const db = await context.openDb();
    await context.request(context.store(db, "readwrite").put(entry));
  }

  async function countEntries() {
    const db = await context.openDb();
    return context.request(context.store(db, "readonly").count());
  }

  async function allEntries() {
    const db = await context.openDb();
    return plain(await context.request(context.store(db, "readonly").getAll()));
  }

  return { bg: context, prefs, fetchCalls, sentToTabs, logs, listeners, send, putEntry, countEntries, allEntries };
}
