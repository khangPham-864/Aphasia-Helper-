import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

import {
  clearPages,
  dumpPages,
  insertPages,
  installFakeIndexedDB,
} from "./fake-idb.mjs";

const backgroundPath = resolve(
  dirname(fileURLToPath(import.meta.url)),
  "../../../src/frontend/ChromeExtension/background.js"
);

const storage = { cachePages: true, allowLargePages: false };
const sent = [];
const messageListeners = [];
const historyListeners = [];
let fetchHandler = async () => ({
  ok: true,
  status: 200,
  async json() {
    return { simplified: "<p>ok</p>" };
  },
});

const chrome = {
  storage: {
    local: {
      async get(defaults) {
        return { ...defaults, ...storage };
      },
    },
  },
  runtime: {
    onMessage: {
      addListener(fn) {
        messageListeners.push(fn);
      },
    },
    lastError: undefined,
  },
  webNavigation: {
    onHistoryStateUpdated: {
      addListener(fn) {
        historyListeners.push(fn);
      },
    },
  },
  tabs: {
    sendMessage(tabId, message, callback) {
      sent.push({ tabId, message });
      if (callback) callback();
    },
  },
  sidePanel: {
    setPanelBehavior() {
      return Promise.resolve();
    },
  },
};

let installed = false;

export async function installBackground() {
  if (installed) return;
  const { indexedDB, IDBKeyRange } = installFakeIndexedDB();
  globalThis.indexedDB = indexedDB;
  globalThis.IDBKeyRange = IDBKeyRange;
  globalThis.chrome = chrome;
  globalThis.fetch = (url, init) => fetchHandler(url, init);
  vm.runInThisContext(readFileSync(backgroundPath, "utf8"), {
    filename: backgroundPath,
  });
  for (let i = 0; i < 10; i += 1) {
    await new Promise((resolve) => setTimeout(resolve, 0));
  }
  installed = true;
}

export function setStorage(next) {
  storage.cachePages = true;
  storage.allowLargePages = false;
  Object.assign(storage, next);
}

export function setFetch(handler) {
  fetchHandler = handler;
}

export function resetHarness() {
  clearPages();
  sent.length = 0;
  setStorage({});
  setFetch(async () => ({
    ok: true,
    status: 200,
    async json() {
      return { simplified: "<p>ok</p>" };
    },
  }));
}

export function pages() {
  return dumpPages();
}

export function insert(records) {
  insertPages(records);
}

export function sentMessages() {
  return sent;
}

export function historyListener() {
  return historyListeners[0];
}

export function send(message) {
  const listener = messageListeners[0];
  return new Promise((resolve) => {
    let settled = false;
    const keep = listener(message, {}, (value) => {
      settled = true;
      resolve(value);
    });
    if (!keep && !settled) resolve(undefined);
  });
}

export function sweep() {
  return globalThis.sweepExpired();
}
