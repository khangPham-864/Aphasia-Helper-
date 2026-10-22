const test = require("node:test");
const assert = require("node:assert/strict");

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

function clampLevel(value) {
  const n = Number(value);
  if (n === 1 || n === 2 || n === 3) return n;
  return 2;
}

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

const BLOCKED_SITES = [
  { host: "mail.google.com" },
  { host: "docs.google.com" },
  { host: "drive.google.com" },
  { host: "calendar.google.com" },
  { host: "meet.google.com" },
  { host: "chat.google.com" },
  { host: "keep.google.com" },
  { host: "maps.google.com" },
  { host: "google.com", paths: ["/maps"] },
  { host: "outlook.live.com" },
  { host: "outlook.office.com" },
  { host: "outlook.office365.com" },
  { host: "teams.microsoft.com" },
  { host: "teams.live.com" },
  { host: "onedrive.live.com" },
  { host: "sharepoint.com" },
  { host: "office.com" },
  { host: "mail.yahoo.com" },
  { host: "mail.proton.me" },
  { host: "web.whatsapp.com" },
  { host: "messenger.com" },
  { host: "web.telegram.org" },
  { host: "app.slack.com" },
  { host: "discord.com", paths: ["/channels"] },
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

const SIMPLIFY_URL = "http://localhost:8080/simplify";
const MAX_PAGE_CHARS = 250000;

const state = {
  cachePages: true,
  allowLargePages: false,
  cacheHit: null,
  fetchCalls: 0,
};

async function cacheEnabled() {
  return state.cachePages;
}

async function largePagesAllowed() {
  return state.allowLargePages;
}

async function cacheGet() {
  return state.cacheHit;
}

async function cachePut() {}

async function handleSimplify(message) {
  const level = clampLevel(message.level);
  const provider = message.provider || "gemini";
  const href = cacheUrl(message.url);
  const useCache = href !== null && (await cacheEnabled());
  const force = Boolean(message.force);

  if (isBlockedSite(message.url)) {
    return { simplified: null, status: "blocked" };
  }

  if (useCache && !force) {
    const hit = await cacheGet(href, level);
    if (hit) return { simplified: hit, cached: true };
  }

  const size = message.text ? message.text.length : 0;
  if (size > MAX_PAGE_CHARS && !(await largePagesAllowed())) {
    return { simplified: null, status: "too_large" };
  }

  state.fetchCalls += 1;
  const res = await fetch(SIMPLIFY_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: message.text, level, provider }),
  });
  const data = await res.json();
  if (!data || !data.simplified) return { simplified: null, status: 500 };
  return { simplified: data.simplified, cached: false };
}

// FE-01. "page", "too_large", "blocked", 0, and 502 return the five named panel sentences. 0 and 502 both return "Cannot connect. Try later."
test("FE-01 named failure sentences", () => {
  assert.equal(messageForFailure("page"), STATUS_PAGE);
  assert.equal(messageForFailure("too_large"), STATUS_TOO_LARGE);
  assert.equal(messageForFailure("blocked"), STATUS_BLOCKED);
  assert.equal(messageForFailure(0), STATUS_SERVER);
  assert.equal(messageForFailure(502), STATUS_SERVER);
});

// FE-02. 400, 422, 500, 503, and 504 return "Cannot make words easier. Try later."
test("FE-02 other failure codes", () => {
  for (const code of [400, 422, 500, 503, 504]) {
    assert.equal(messageForFailure(code), STATUS_LLM);
  }
});

// FE-03. Levels 1, 2, and 3 stay. "2" becomes 2. 0, 4, and null become 2.
test("FE-03 clampLevel", () => {
  assert.equal(clampLevel(1), 1);
  assert.equal(clampLevel(2), 2);
  assert.equal(clampLevel(3), 3);
  assert.equal(clampLevel(0), 2);
  assert.equal(clampLevel(4), 2);
  assert.equal(clampLevel("2"), 2);
  assert.equal(clampLevel(null), 2);
});

// FE-04. https://mail.google.com/ and https://docs.google.com/document/d/1 are blocked.
test("FE-04 blocked hosts", () => {
  assert.equal(isBlockedSite("https://mail.google.com/"), true);
  assert.equal(isBlockedSite("https://docs.google.com/document/d/1"), true);
});

// FE-05. /maps and /maps/place/x are blocked. /search is allowed. Figma /design/abc is blocked. Figma /files is allowed.
test("FE-05 blocked paths", () => {
  assert.equal(isBlockedSite("https://www.google.com/maps"), true);
  assert.equal(isBlockedSite("https://www.google.com/maps/place/x"), true);
  assert.equal(isBlockedSite("https://www.google.com/search"), false);
  assert.equal(isBlockedSite("https://www.figma.com/design/abc"), true);
  assert.equal(isBlockedSite("https://www.figma.com/files"), false);
});

// FE-06. https://evil-notion.so/ is allowed. https://www.notion.so/ is blocked.
test("FE-06 subdomain rule", () => {
  assert.equal(isBlockedSite("https://evil-notion.so/"), false);
  assert.equal(isBlockedSite("https://www.notion.so/"), true);
});

// FE-07. chrome://extensions, about:blank, and "" produce a null cache key.
test("FE-07 cacheUrl rejects non-http", () => {
  assert.equal(cacheUrl("chrome://extensions"), null);
  assert.equal(cacheUrl("about:blank"), null);
  assert.equal(cacheUrl(""), null);
});

// FE-08. https://example.com/a and the same URL plus #section produce one cache key.
test("FE-08 cacheUrl drops the fragment", () => {
  const bare = "https://example.com/a";
  assert.equal(cacheUrl(bare), cacheUrl(bare + "#section"));
});

// FE-09. 250000 characters is sent. 250001 returns too_large unless Allow big pages is on. A cache hit returns before that check.
test("FE-09 page size limit", async () => {
  global.fetch = async () => ({
    ok: true,
    json: async () => ({ simplified: "<p>ok</p>" }),
  });

  state.cachePages = true;
  state.allowLargePages = false;
  state.cacheHit = null;
  state.fetchCalls = 0;
  const atLimit = await handleSimplify({
    text: "a".repeat(250000),
    url: "https://example.com/a",
    level: 2,
    provider: "mock",
  });
  assert.equal(atLimit.simplified, "<p>ok</p>");
  assert.equal(state.fetchCalls, 1);

  state.fetchCalls = 0;
  const over = await handleSimplify({
    text: "a".repeat(250001),
    url: "https://example.com/a",
    level: 2,
    provider: "mock",
  });
  assert.deepEqual(over, { simplified: null, status: "too_large" });
  assert.equal(state.fetchCalls, 0);

  state.allowLargePages = true;
  state.fetchCalls = 0;
  const allowed = await handleSimplify({
    text: "a".repeat(250001),
    url: "https://example.com/a",
    level: 2,
    provider: "mock",
  });
  assert.equal(allowed.simplified, "<p>ok</p>");
  assert.equal(state.fetchCalls, 1);

  state.allowLargePages = false;
  state.cacheHit = "<p>saved</p>";
  state.fetchCalls = 0;
  const cached = await handleSimplify({
    text: "a".repeat(250001),
    url: "https://example.com/a",
    level: 2,
    provider: "mock",
  });
  assert.deepEqual(cached, { simplified: "<p>saved</p>", cached: true });
  assert.equal(state.fetchCalls, 0);
});
