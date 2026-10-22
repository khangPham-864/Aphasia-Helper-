// Automated tests for src/frontend/ChromeExtension/background.js
// Run from tests/frontend:  npm install && npm test

import { test, describe } from "node:test";
import assert from "node:assert/strict";
import {
  loadBackground,
  okResponse,
  errorResponse,
  plain,
  DAY_MS,
} from "./helpers/load-background.mjs";

const PAGE = "https://www.example.com/page";
const BIG_PAGE = "x".repeat(250_001); // one character over MAX_PAGE_CHARS

function simplifyMessage(overrides = {}) {
  return { type: "SIMPLIFY_TEXT", text: "<p>hard words</p>", url: PAGE, level: 2, ...overrides };
}

// ---------------------------------------------------------------------------
// Small helpers
// ---------------------------------------------------------------------------

describe("clampLevel", () => {
  test("keeps levels 1, 2 and 3", async () => {
    const { bg } = await loadBackground();
    assert.equal(bg.clampLevel(1), 1);
    assert.equal(bg.clampLevel(2), 2);
    assert.equal(bg.clampLevel(3), 3);
    assert.equal(bg.clampLevel("3"), 3);
  });

  test("falls back to level 2 for anything else", async () => {
    const { bg } = await loadBackground();
    for (const bad of [0, 4, -1, 2.5, "abc", undefined, null]) {
      assert.equal(bg.clampLevel(bad), 2, `clampLevel(${bad})`);
    }
  });
});

describe("cacheUrl", () => {
  test("removes the #hash so one page has one cache entry", async () => {
    const { bg } = await loadBackground();
    assert.equal(bg.cacheUrl("https://example.com/a#section-2"), "https://example.com/a");
  });

  test("keeps the query string", async () => {
    const { bg } = await loadBackground();
    assert.equal(bg.cacheUrl("https://example.com/a?id=5"), "https://example.com/a?id=5");
  });

  test("does not cache non-web or invalid URLs", async () => {
    const { bg } = await loadBackground();
    for (const url of ["chrome://extensions", "file:///Users/me/a.html", "not a url", "", undefined]) {
      assert.equal(bg.cacheUrl(url), null, `cacheUrl(${url})`);
    }
  });
});

describe("isBlockedSite", () => {
  test("blocks web apps such as Gmail, Google Docs and Teams", async () => {
    const { bg } = await loadBackground();
    for (const url of [
      "https://mail.google.com/mail/u/0/#inbox",
      "https://docs.google.com/document/d/123/edit",
      "https://teams.microsoft.com/",
      "https://uq.sharepoint.com/sites/team", // subdomain of a blocked host
    ]) {
      assert.equal(bg.isBlockedSite(url), true, url);
    }
  });

  test("blocks only the listed paths when a site has paths", async () => {
    const { bg } = await loadBackground();
    assert.equal(bg.isBlockedSite("https://www.google.com/maps/place/Brisbane"), true);
    assert.equal(bg.isBlockedSite("https://www.google.com/search?q=aphasia"), false);
    assert.equal(bg.isBlockedSite("https://discord.com/channels/1/2"), true);
    assert.equal(bg.isBlockedSite("https://discord.com/"), false);
  });

  test("does not block look-alike domains or normal pages", async () => {
    const { bg } = await loadBackground();
    for (const url of [
      "https://notsharepoint.com/",
      "https://mail.google.com.example.com/",
      "https://www.brisbanefestival.com.au/events/riverfire-2026",
      "https://www.servicesaustralia.gov.au/school-years",
    ]) {
      assert.equal(bg.isBlockedSite(url), false, url);
    }
  });

  test("returns false for an invalid URL instead of throwing", async () => {
    const { bg } = await loadBackground();
    assert.equal(bg.isBlockedSite("not a url"), false);
    assert.equal(bg.isBlockedSite(undefined), false);
  });
});

// ---------------------------------------------------------------------------
// Request sent to the backend
// ---------------------------------------------------------------------------

describe("request to the backend", () => {
  test("POSTs { text, level, provider } as JSON to the gateway", async () => {
    const { send, fetchCalls } = await loadBackground();
    await send(simplifyMessage({ level: 1, provider: "openai" }));

    assert.equal(fetchCalls.length, 1);
    const call = fetchCalls[0];
    assert.equal(call.url, "http://localhost:8080/simplify");
    assert.equal(call.options.method, "POST");
    assert.equal(call.options.headers["Content-Type"], "application/json");
    // The backend rejects unknown fields, so the body must have exactly these keys.
    assert.deepEqual(Object.keys(call.body).sort(), ["level", "provider", "text"]);
    assert.deepEqual(call.body, { text: "<p>hard words</p>", level: 1, provider: "openai" });
  });

  test("uses Gemini when no provider is given", async () => {
    const { send, fetchCalls } = await loadBackground();
    await send(simplifyMessage({ provider: undefined }));
    assert.equal(fetchCalls[0].body.provider, "gemini");
  });

  test("sends a safe level even if the message has a bad one", async () => {
    const { send, fetchCalls } = await loadBackground();
    await send(simplifyMessage({ level: 9 }));
    assert.equal(fetchCalls[0].body.level, 2);
  });

  test("does not send the page URL to the backend", async () => {
    const { send, fetchCalls } = await loadBackground();
    await send(simplifyMessage());
    assert.equal(JSON.stringify(fetchCalls[0].body).includes("example.com"), false);
  });
});

// ---------------------------------------------------------------------------
// Results and errors
// ---------------------------------------------------------------------------

describe("handling the backend response", () => {
  test("returns the simplified page", async () => {
    const { send } = await loadBackground({ respond: () => okResponse("<p>easy</p>") });
    assert.deepEqual(plain(await send(simplifyMessage())), { simplified: "<p>easy</p>", cached: false });
  });

  test("passes on the backend's HTTP error code", async () => {
    for (const status of [400, 422, 500, 502, 503, 504]) {
      const { send } = await loadBackground({ respond: () => errorResponse(status) });
      assert.deepEqual(plain(await send(simplifyMessage())), { simplified: null, status }, `HTTP ${status}`);
    }
  });

  test("returns status 0 when the backend cannot be reached", async () => {
    const { send } = await loadBackground({
      respond: () => {
        throw new TypeError("Failed to fetch");
      },
    });
    assert.deepEqual(plain(await send(simplifyMessage())), { simplified: null, status: 0 });
  });

  test("treats an empty simplified page as an error", async () => {
    const { send, countEntries } = await loadBackground({ respond: () => okResponse("") });
    assert.deepEqual(plain(await send(simplifyMessage())), { simplified: null, status: 500 });
    assert.equal(await countEntries(), 0); // nothing empty is cached
  });

  test("does not cache failed requests", async () => {
    const { send, countEntries } = await loadBackground({ respond: () => errorResponse(503) });
    await send(simplifyMessage());
    assert.equal(await countEntries(), 0);
  });
});

// ---------------------------------------------------------------------------
// Block list and page size limit
// ---------------------------------------------------------------------------

describe("block list", () => {
  test("refuses blocked sites without calling the backend", async () => {
    const { send, fetchCalls, countEntries } = await loadBackground();
    const result = await send(simplifyMessage({ url: "https://mail.google.com/mail/u/0/" }));
    assert.deepEqual(plain(result), { simplified: null, status: "blocked" });
    assert.equal(fetchCalls.length, 0);
    assert.equal(await countEntries(), 0);
  });
});

describe("page size limit", () => {
  test("refuses pages over 250,000 characters by default", async () => {
    const { send, fetchCalls } = await loadBackground();
    const result = await send(simplifyMessage({ text: BIG_PAGE }));
    assert.deepEqual(plain(result), { simplified: null, status: "too_large" });
    assert.equal(fetchCalls.length, 0);
  });

  test("allows a page exactly at the limit", async () => {
    const { send, fetchCalls } = await loadBackground();
    await send(simplifyMessage({ text: "x".repeat(250_000) }));
    assert.equal(fetchCalls.length, 1);
  });

  test("sends big pages when 'Allow big pages' is on", async () => {
    const { send, fetchCalls } = await loadBackground({ storage: { allowLargePages: true } });
    await send(simplifyMessage({ text: BIG_PAGE }));
    assert.equal(fetchCalls.length, 1);
  });

  test("still serves a big page from the cache, because that costs nothing", async () => {
    const { send, putEntry, fetchCalls } = await loadBackground();
    await putEntry({ href: PAGE, level: 2, simplified: "<p>saved</p>", savedAt: Date.now() });
    const result = await send(simplifyMessage({ text: BIG_PAGE }));
    assert.deepEqual(plain(result), { simplified: "<p>saved</p>", cached: true });
    assert.equal(fetchCalls.length, 0);
  });
});

// ---------------------------------------------------------------------------
// Cache ("Save pages")
// ---------------------------------------------------------------------------

describe("cache", () => {
  test("the second visit is served from the cache", async () => {
    const { send, fetchCalls } = await loadBackground();
    await send(simplifyMessage());
    const second = await send(simplifyMessage());
    assert.deepEqual(plain(second), { simplified: "<p>easy</p>", cached: true });
    assert.equal(fetchCalls.length, 1);
  });

  test("a different #hash on the same page uses the same cache entry", async () => {
    const { send, fetchCalls } = await loadBackground();
    await send(simplifyMessage({ url: PAGE + "#top" }));
    await send(simplifyMessage({ url: PAGE + "#bottom" }));
    assert.equal(fetchCalls.length, 1);
  });

  test("each level is cached separately", async () => {
    const { send, fetchCalls } = await loadBackground();
    await send(simplifyMessage({ level: 1 }));
    await send(simplifyMessage({ level: 2 }));
    assert.equal(fetchCalls.length, 2);
  });

  test("Refresh (force) skips the cache and saves the new result", async () => {
    let n = 0;
    const { send, fetchCalls } = await loadBackground({ respond: () => okResponse(`<p>v${++n}</p>`) });
    await send(simplifyMessage());
    const refreshed = await send(simplifyMessage({ force: true }));
    assert.deepEqual(plain(refreshed), { simplified: "<p>v2</p>", cached: false });
    const after = await send(simplifyMessage());
    assert.deepEqual(plain(after), { simplified: "<p>v2</p>", cached: true });
    assert.equal(fetchCalls.length, 2);
  });

  test("nothing is saved when 'Save pages' is off", async () => {
    const { send, fetchCalls, countEntries } = await loadBackground({ storage: { cachePages: false } });
    await send(simplifyMessage());
    await send(simplifyMessage());
    assert.equal(fetchCalls.length, 2);
    assert.equal(await countEntries(), 0);
  });

  test("non-web pages are simplified but not saved", async () => {
    const { send, fetchCalls, countEntries } = await loadBackground();
    const result = await send(simplifyMessage({ url: "file:///Users/me/page.html" }));
    assert.equal(plain(result).simplified, "<p>easy</p>");
    assert.equal(fetchCalls.length, 1);
    assert.equal(await countEntries(), 0);
  });

  test("entries older than 14 days are not used", async () => {
    const { send, putEntry, fetchCalls, allEntries } = await loadBackground();
    await putEntry({ href: PAGE, level: 2, simplified: "<p>old</p>", savedAt: Date.now() - 15 * DAY_MS });
    const result = await send(simplifyMessage());
    assert.deepEqual(plain(result), { simplified: "<p>easy</p>", cached: false });
    assert.equal(fetchCalls.length, 1);
    const entries = await allEntries();
    assert.equal(entries.length, 1);
    assert.equal(entries[0].simplified, "<p>easy</p>");
  });

  test("keeps at most 100 pages and removes the oldest first", async () => {
    const { bg, putEntry, countEntries, allEntries } = await loadBackground();
    const now = Date.now();
    for (let i = 0; i < 100; i++) {
      await putEntry({ href: `https://example.com/${i}`, level: 2, simplified: "<p>x</p>", savedAt: now - 100_000 + i });
    }
    await bg.cachePut("https://example.com/new", 2, "<p>new</p>");

    assert.equal(await countEntries(), 100);
    const hrefs = (await allEntries()).map((e) => e.href);
    assert.equal(hrefs.includes("https://example.com/0"), false); // oldest removed
    assert.equal(hrefs.includes("https://example.com/new"), true);
  });

  test("start-up sweep removes expired entries and keeps fresh ones", async () => {
    const { bg, putEntry, allEntries } = await loadBackground();
    await putEntry({ href: "https://example.com/old", level: 1, simplified: "a", savedAt: Date.now() - 20 * DAY_MS });
    await putEntry({ href: "https://example.com/new", level: 1, simplified: "b", savedAt: Date.now() });
    await bg.sweepExpired();
    assert.deepEqual((await allEntries()).map((e) => e.href), ["https://example.com/new"]);
  });
});

describe("cache messages from the side panel", () => {
  test("CACHE_PEEK reports whether a page and level are saved", async () => {
    const { send } = await loadBackground();
    await send(simplifyMessage({ level: 1 }));
    assert.deepEqual(plain(await send({ type: "CACHE_PEEK", url: PAGE, level: 1 })), { hit: true });
    assert.deepEqual(plain(await send({ type: "CACHE_PEEK", url: PAGE, level: 3 })), { hit: false });
    assert.deepEqual(plain(await send({ type: "CACHE_PEEK", url: "chrome://newtab", level: 1 })), { hit: false });
  });

  test("CACHE_PEEK is always a miss when 'Save pages' is off", async () => {
    const { send, putEntry } = await loadBackground({ storage: { cachePages: false } });
    await putEntry({ href: PAGE, level: 2, simplified: "<p>x</p>", savedAt: Date.now() });
    assert.deepEqual(plain(await send({ type: "CACHE_PEEK", url: PAGE, level: 2 })), { hit: false });
  });

  test("CACHE_DELETE removes every level of one page only", async () => {
    const { send, allEntries } = await loadBackground();
    for (const level of [1, 2, 3]) await send(simplifyMessage({ level }));
    await send(simplifyMessage({ url: "https://other.example.com/", level: 1 }));

    assert.deepEqual(plain(await send({ type: "CACHE_DELETE", url: PAGE + "#x" })), { ok: true });
    assert.deepEqual((await allEntries()).map((e) => e.href), ["https://other.example.com/"]);
  });

  test("CACHE_CLEAR removes everything", async () => {
    const { send, countEntries } = await loadBackground();
    await send(simplifyMessage({ level: 1 }));
    await send(simplifyMessage({ url: "https://other.example.com/" }));
    assert.deepEqual(plain(await send({ type: "CACHE_CLEAR" })), { ok: true });
    assert.equal(await countEntries(), 0);
  });

  test("unknown message types are ignored", async () => {
    const { listeners } = await loadBackground();
    assert.equal(listeners.message({ type: "SOMETHING_ELSE" }, {}, () => {}), undefined);
  });
});

// ---------------------------------------------------------------------------
// Navigation inside single-page apps
// ---------------------------------------------------------------------------

describe("page changes", () => {
  test("tells the tab when its URL changes without a reload", async () => {
    const { listeners, sentToTabs } = await loadBackground();
    listeners.history({ frameId: 0, tabId: 7 });
    assert.deepEqual(plain(sentToTabs), [{ tabId: 7, message: { type: "PAGE_CHANGED" } }]);
  });

  test("ignores URL changes inside iframes", async () => {
    const { listeners, sentToTabs } = await loadBackground();
    listeners.history({ frameId: 3, tabId: 7 });
    assert.equal(sentToTabs.length, 0);
  });
});
