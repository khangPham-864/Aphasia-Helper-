import assert from "node:assert/strict";
import { before, beforeEach, test } from "node:test";

import {
  historyListener,
  insert,
  installBackground,
  pages,
  resetHarness,
  send,
  sentMessages,
  setFetch,
  setStorage,
  sweep,
} from "./helpers/load-background.mjs";

const DAY = 24 * 60 * 60 * 1000;

function ok(simplified) {
  return {
    ok: true,
    status: 200,
    async json() {
      return { simplified };
    },
  };
}

function http(status) {
  return {
    ok: false,
    status,
    async json() {
      return {};
    },
  };
}

before(async () => {
  await installBackground();
});

beforeEach(() => {
  resetHarness();
});

// FE-10. The POST body is exactly text, level, and provider, sent to localhost:8080/simplify. A missing provider is gemini. Level 9 is sent as 2. The page URL is not in the body.
test("FE-10 post body", async () => {
  const calls = [];
  setFetch(async (url, init) => {
    calls.push({ url, body: JSON.parse(init.body), method: init.method });
    return ok("<p>out</p>");
  });

  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/a",
    level: 1,
    provider: "openai",
  });
  resetHarness();
  setFetch(async (url, init) => {
    calls.push({ url, body: JSON.parse(init.body), method: init.method });
    return ok("<p>out</p>");
  });
  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/b",
    level: 2,
  });
  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/c",
    level: 9,
    provider: "gemini",
  });

  assert.equal(calls.length, 3);
  for (const call of calls) {
    assert.equal(call.url, "http://localhost:8080/simplify");
    assert.equal(call.method, "POST");
    assert.deepEqual(Object.keys(call.body), ["text", "level", "provider"]);
    assert.equal(call.body.url, undefined);
  }
  assert.equal(calls[0].body.level, 1);
  assert.equal(calls[0].body.provider, "openai");
  assert.equal(calls[1].body.provider, "gemini");
  assert.equal(calls[2].body.level, 2);
});

// FE-11. HTTP 400, 422, 500, 502, 503, and 504 come back as { simplified: null, status }. A thrown fetch is status 0. An empty string is status 500 and is not saved. A 503 is not saved.
test("FE-11 backend responses", async () => {
  for (const status of [400, 422, 500, 502, 503, 504]) {
    resetHarness();
    setFetch(async () => http(status));
    const result = await send({
      type: "SIMPLIFY_TEXT",
      text: "<p>a</p>",
      url: "https://example.com/status",
      level: 2,
      provider: "mock",
    });
    assert.deepEqual(result, { simplified: null, status });
    assert.equal(pages().length, 0);
  }

  resetHarness();
  setFetch(async () => {
    throw new Error("down");
  });
  const thrown = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/down",
    level: 2,
    provider: "mock",
  });
  assert.deepEqual(thrown, { simplified: null, status: 0 });

  resetHarness();
  setFetch(async () => ok(""));
  const empty = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/empty",
    level: 2,
    provider: "mock",
  });
  assert.deepEqual(empty, { simplified: null, status: 500 });
  assert.equal(pages().length, 0);
});

// FE-12. A blocked host returns status "blocked", makes no request, and stores nothing.
test("FE-12 blocked host", async () => {
  let calls = 0;
  setFetch(async () => {
    calls += 1;
    return ok("<p>no</p>");
  });
  const result = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://mail.google.com/mail/u/0/",
    level: 2,
    provider: "mock",
  });
  assert.deepEqual(result, { simplified: null, status: "blocked" });
  assert.equal(calls, 0);
  assert.equal(pages().length, 0);
});

// FE-13. A second visit is cached. #top and #bottom share one entry. Levels are cached separately. force:true skips the saved copy and stores the new HTML.
test("FE-13 cache hit fragment level and refresh", async () => {
  let calls = 0;
  setFetch(async () => {
    calls += 1;
    return ok("<p>saved</p>");
  });
  const first = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/a#top",
    level: 2,
    provider: "mock",
  });
  const second = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/a#bottom",
    level: 2,
    provider: "mock",
  });
  assert.equal(first.cached, false);
  assert.deepEqual(second, { simplified: "<p>saved</p>", cached: true });
  assert.equal(calls, 1);
  assert.equal(pages().length, 1);

  const otherLevel = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/a",
    level: 1,
    provider: "mock",
  });
  assert.equal(otherLevel.cached, false);
  assert.equal(calls, 2);

  setFetch(async () => {
    calls += 1;
    return ok("<p>fresh</p>");
  });
  const refreshed = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/a",
    level: 2,
    provider: "mock",
    force: true,
  });
  assert.equal(refreshed.simplified, "<p>fresh</p>");
  assert.equal(refreshed.cached, false);
  assert.equal(calls, 3);
  const stored = pages().find((entry) => entry.level === 2);
  assert.equal(stored.simplified, "<p>fresh</p>");
});

// FE-14. Save pages off calls the backend twice and stores nothing. A file:// URL can be simplified and is not stored.
test("FE-14 not stored", async () => {
  let calls = 0;
  setFetch(async () => {
    calls += 1;
    return ok("<p>out</p>");
  });
  setStorage({ cachePages: false });
  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/a",
    level: 2,
    provider: "mock",
  });
  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/a",
    level: 2,
    provider: "mock",
  });
  assert.equal(calls, 2);
  assert.equal(pages().length, 0);

  setStorage({ cachePages: true });
  const fileResult = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "file:///C:/page.html",
    level: 2,
    provider: "mock",
  });
  assert.equal(fileResult.simplified, "<p>out</p>");
  assert.equal(pages().length, 0);
  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "file:///C:/page.html",
    level: 2,
    provider: "mock",
  });
  assert.equal(calls, 4);
});

// FE-15. An entry older than 14 days is not used. The store stays at 100 and drops the oldest. Startup removes expired entries and keeps fresh ones.
test("FE-15 age and size", async () => {
  const href = "https://example.com/old";
  insert([
    {
      href,
      level: 2,
      simplified: "<p>stale</p>",
      savedAt: Date.now() - 15 * DAY,
    },
  ]);
  let calls = 0;
  setFetch(async () => {
    calls += 1;
    return ok("<p>new</p>");
  });
  const result = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: href,
    level: 2,
    provider: "mock",
  });
  assert.equal(result.simplified, "<p>new</p>");
  assert.equal(result.cached, false);
  assert.equal(calls, 1);

  resetHarness();
  calls = 0;
  setFetch(async (url, init) => {
    calls += 1;
    const body = JSON.parse(init.body);
    return ok(body.text);
  });
  for (let i = 0; i < 101; i += 1) {
    await send({
      type: "SIMPLIFY_TEXT",
      text: "<p>" + i + "</p>",
      url: "https://example.com/p" + i,
      level: 2,
      provider: "mock",
    });
  }
  assert.equal(pages().length, 100);
  assert.equal(
    pages().some((entry) => entry.href === "https://example.com/p0"),
    false
  );
  const kept = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>1</p>",
    url: "https://example.com/p1",
    level: 2,
    provider: "mock",
  });
  assert.equal(kept.cached, true);
  const again = await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>0</p>",
    url: "https://example.com/p0",
    level: 2,
    provider: "mock",
  });
  assert.equal(again.cached, false);

  resetHarness();
  insert([
    {
      href: "https://example.com/expired",
      level: 2,
      simplified: "<p>old</p>",
      savedAt: Date.now() - 15 * DAY,
    },
    {
      href: "https://example.com/fresh",
      level: 2,
      simplified: "<p>fresh</p>",
      savedAt: Date.now(),
    },
  ]);
  await sweep();
  const left = pages();
  assert.equal(left.length, 1);
  assert.equal(left[0].href, "https://example.com/fresh");
});

// FE-16. CACHE_PEEK hits only that URL and level, and misses when Save pages is off. CACHE_DELETE removes every level of one page. CACHE_CLEAR removes every page.
test("FE-16 cache messages", async () => {
  setFetch(async () => ok("<p>saved</p>"));
  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>a</p>",
    url: "https://example.com/a",
    level: 2,
    provider: "mock",
  });
  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>b</p>",
    url: "https://example.com/b",
    level: 1,
    provider: "mock",
  });
  await send({
    type: "SIMPLIFY_TEXT",
    text: "<p>b</p>",
    url: "https://example.com/b",
    level: 2,
    provider: "mock",
  });

  assert.deepEqual(
    await send({ type: "CACHE_PEEK", url: "https://example.com/a", level: 2 }),
    { hit: true }
  );
  assert.deepEqual(
    await send({ type: "CACHE_PEEK", url: "https://example.com/a", level: 1 }),
    { hit: false }
  );
  setStorage({ cachePages: false });
  assert.deepEqual(
    await send({ type: "CACHE_PEEK", url: "https://example.com/a", level: 2 }),
    { hit: false }
  );
  setStorage({ cachePages: true });

  await send({ type: "CACHE_DELETE", url: "https://example.com/b" });
  assert.deepEqual(
    await send({ type: "CACHE_PEEK", url: "https://example.com/b", level: 1 }),
    { hit: false }
  );
  assert.deepEqual(
    await send({ type: "CACHE_PEEK", url: "https://example.com/b", level: 2 }),
    { hit: false }
  );
  assert.deepEqual(
    await send({ type: "CACHE_PEEK", url: "https://example.com/a", level: 2 }),
    { hit: true }
  );

  await send({ type: "CACHE_CLEAR" });
  assert.deepEqual(
    await send({ type: "CACHE_PEEK", url: "https://example.com/a", level: 2 }),
    { hit: false }
  );
  assert.equal(pages().length, 0);
});

// FE-17. A top-frame history change sends PAGE_CHANGED to that tab. An iframe does not.
test("FE-17 history", () => {
  historyListener()({ frameId: 0, tabId: 7 });
  assert.deepEqual(sentMessages(), [
    { tabId: 7, message: { type: "PAGE_CHANGED" } },
  ]);
  sentMessages().length = 0;
  historyListener()({ frameId: 1, tabId: 7 });
  assert.deepEqual(sentMessages(), []);
});
