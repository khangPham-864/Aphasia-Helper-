const databases = new Map();

function typeRank(value) {
  if (typeof value === "number") return 1;
  if (typeof value === "string") return 3;
  if (Array.isArray(value)) return 5;
  throw new Error("Unsupported key type");
}

function compareKeys(left, right) {
  const leftRank = typeRank(left);
  const rightRank = typeRank(right);
  if (leftRank !== rightRank) return leftRank - rightRank;
  if (leftRank === 1) return left - right;
  if (leftRank === 3) {
    if (left < right) return -1;
    if (left > right) return 1;
    return 0;
  }
  const length = Math.min(left.length, right.length);
  for (let i = 0; i < length; i += 1) {
    const compared = compareKeys(left[i], right[i]);
    if (compared !== 0) return compared;
  }
  return left.length - right.length;
}

function extract(keyPath, value) {
  if (Array.isArray(keyPath)) return keyPath.map((part) => value[part]);
  return value[keyPath];
}

function inRange(key, range) {
  if (!range) return true;
  if (range.lower !== undefined) {
    const compared = compareKeys(key, range.lower);
    if (compared < 0 || (compared === 0 && range.lowerOpen)) return false;
  }
  if (range.upper !== undefined) {
    const compared = compareKeys(key, range.upper);
    if (compared > 0 || (compared === 0 && range.upperOpen)) return false;
  }
  return true;
}

function schedule(fill) {
  const request = {};
  queueMicrotask(() => {
    fill(request);
    if (typeof request.onsuccess === "function") request.onsuccess();
  });
  return request;
}

function findRecord(store, key) {
  return store.records.find(
    (record) => compareKeys(extract(store.keyPath, record), key) === 0
  );
}

function makeStoreApi(store) {
  return {
    get(key) {
      return schedule((request) => {
        request.result = findRecord(store, key);
      });
    },
    put(value) {
      return schedule((request) => {
        const key = extract(store.keyPath, value);
        const index = store.records.findIndex(
          (record) => compareKeys(extract(store.keyPath, record), key) === 0
        );
        if (index >= 0) store.records[index] = value;
        else store.records.push(value);
        request.result = key;
      });
    },
    delete(range) {
      return schedule((request) => {
        store.records = store.records.filter(
          (record) => !inRange(extract(store.keyPath, record), range)
        );
        request.result = undefined;
      });
    },
    clear() {
      return schedule((request) => {
        store.records.length = 0;
        request.result = undefined;
      });
    },
    count() {
      return schedule((request) => {
        request.result = store.records.length;
      });
    },
    index(name) {
      const index = store.indexes.get(name);
      if (!index) throw new Error("Missing index " + name);
      return { openCursor: (range) => openCursor(store, index.keyPath, range) };
    },
  };
}

function openCursor(store, keyPath, range) {
  const sorted = store.records
    .filter((record) => inRange(extract(keyPath, record), range))
    .sort((left, right) =>
      compareKeys(extract(keyPath, left), extract(keyPath, right))
    );
  let position = 0;
  const request = {};
  const step = () => {
    queueMicrotask(() => {
      if (position >= sorted.length) {
        request.result = null;
      } else {
        const record = sorted[position];
        request.result = {
          get value() {
            return record;
          },
          delete() {
            const index = store.records.indexOf(record);
            if (index >= 0) store.records.splice(index, 1);
          },
          continue() {
            position += 1;
            step();
          },
        };
      }
      if (typeof request.onsuccess === "function") request.onsuccess();
    });
  };
  step();
  return request;
}

function makeDb(name) {
  const db = {
    name,
    version: 0,
    stores: new Map(),
    close() {},
  };
  db.objectStoreNames = { contains: (storeName) => db.stores.has(storeName) };
  db.createObjectStore = (storeName, options) => {
    const store = {
      keyPath: options.keyPath,
      records: [],
      indexes: new Map(),
    };
    db.stores.set(storeName, store);
    return {
      createIndex(indexName, keyPath) {
        store.indexes.set(indexName, { keyPath });
      },
    };
  };
  db.transaction = (storeName) => {
    const store = db.stores.get(storeName);
    return { objectStore: () => makeStoreApi(store) };
  };
  return db;
}

export function installFakeIndexedDB() {
  const indexedDB = {
    open(name, version) {
      const request = {};
      queueMicrotask(() => {
        let db = databases.get(name);
        if (!db) {
          db = makeDb(name);
          databases.set(name, db);
        }
        request.result = db;
        if (db.version < version) {
          if (typeof request.onupgradeneeded === "function") {
            request.onupgradeneeded();
          }
          db.version = version;
        }
        if (typeof request.onsuccess === "function") request.onsuccess();
      });
      return request;
    },
    deleteDatabase(name) {
      return schedule(() => {
        databases.delete(name);
      });
    },
  };
  const IDBKeyRange = {
    bound(lower, upper) {
      return { lower, upper, lowerOpen: false, upperOpen: false };
    },
    upperBound(upper) {
      return { upper, lowerOpen: false, upperOpen: false };
    },
  };
  return { indexedDB, IDBKeyRange };
}

export function clearPages() {
  const db = databases.get("aphasia-cache");
  const store = db && db.stores.get("pages");
  if (store) store.records.length = 0;
}

export function insertPages(records) {
  const store = databases.get("aphasia-cache").stores.get("pages");
  for (const record of records) store.records.push({ ...record });
}

export function dumpPages() {
  const db = databases.get("aphasia-cache");
  const store = db && db.stores.get("pages");
  if (!store) return [];
  return store.records.map((record) => ({ ...record }));
}
