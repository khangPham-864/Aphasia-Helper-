const SKIP_TAGS = new Set(["SCRIPT", "STYLE", "NOSCRIPT"]);
const CANDIDATE_SELECTOR = "h1, h2, h3, h4, h5, h6, p, li, a, button, img";
const PANEL_ID = "aphasia-hci-panel";

// Filenames under icons/. Unicode is the documented fallback if an image fails to load.
const ICON_MAP = {
  "[INFO]": "icons/info.svg",
  "[TIME]": "icons/clock.svg",
  "[WARNING]": "icons/warning.svg",
  "[PERSON]": "icons/person.svg",
  "[LOCATION]": "icons/pin.svg",
  "[ACTION]": "icons/arrow.svg",
  "[MONEY]": "icons/dollar.svg",
  "[DEFINITION]": "icons/definition.svg"
};

const ICON_FALLBACK = {
  "[INFO]": "i",
  "[TIME]": "t",
  "[WARNING]": "!",
  "[PERSON]": "p",
  "[LOCATION]": "l",
  "[ACTION]": ">",
  "[MONEY]": "$",
  "[DEFINITION]": "d"
};

function isVisible(el) {
  if (!el || el.nodeType !== 1) {
    return false;
  }
  if (el.getAttribute("aria-hidden") === "true") {
    return false;
  }
  const style = window.getComputedStyle(el);
  if (style.display === "none" || style.visibility === "hidden") {
    return false;
  }
  return true;
}

function elementType(el) {
  const tag = el.tagName;
  if (tag === "H1" || tag === "H2" || tag === "H3" || tag === "H4" || tag === "H5" || tag === "H6") {
    return "heading";
  }
  if (tag === "P") {
    return "paragraph";
  }
  if (tag === "LI") {
    return "list_item";
  }
  if (tag === "A") {
    return "link";
  }
  if (tag === "BUTTON") {
    return "button";
  }
  if (tag === "IMG") {
    return "image_alt";
  }
  return null;
}

function visibleText(el, type) {
  if (type === "image_alt") {
    return (el.getAttribute("alt") || "").trim();
  }
  return (el.innerText || el.textContent || "").trim();
}

function extractBlocks() {
  const blocks = [];
  let n = 1;
  const candidates = document.querySelectorAll(CANDIDATE_SELECTOR);
  for (const el of candidates) {
    if (SKIP_TAGS.has(el.tagName) || el.id === PANEL_ID) {
      continue;
    }
    if (el.closest("#" + PANEL_ID)) {
      continue;
    }
    if (!isVisible(el)) {
      continue;
    }
    const type = elementType(el);
    if (!type) {
      continue;
    }
    if (type !== "image_alt") {
      const ancestor = el.parentElement && el.parentElement.closest(CANDIDATE_SELECTOR);
      if (ancestor && ancestor !== el && ancestor.id !== PANEL_ID) {
        continue;
      }
    }
    const text = visibleText(el, type);
    if (!text) {
      continue;
    }
    blocks.push({
      block_id: "block-" + n,
      element_type: type,
      text: text
    });
    n += 1;
  }
  return {
    url_domain: location.hostname,
    blocks: blocks
  };
}

function iconSrc(label) {
  return ICON_MAP[label] || ICON_MAP["[INFO]"];
}

function iconFallback(label) {
  return ICON_FALLBACK[label] || ICON_FALLBACK["[INFO]"];
}

function drawHci(data) {
  const existing = document.getElementById(PANEL_ID);
  if (existing) {
    existing.remove();
  }

  const panel = document.createElement("aside");
  panel.id = PANEL_ID;
  panel.setAttribute("role", "complementary");
  panel.style.position = "fixed";
  panel.style.top = "12px";
  panel.style.right = "12px";
  panel.style.zIndex = "2147483647";
  panel.style.maxWidth = "360px";
  panel.style.maxHeight = "80vh";
  panel.style.overflow = "auto";
  panel.style.background = "#ffffff";
  panel.style.color = "#111111";
  panel.style.border = "1px solid #333333";
  panel.style.padding = "16px";
  panel.style.boxSizing = "border-box";
  panel.style.fontFamily = "sans-serif";
  panel.style.lineHeight = "1.5";

  const blocks = (data && data.blocks) || [];
  for (const block of blocks) {
    const headline = document.createElement("h2");
    headline.textContent = block.headline || "";
    headline.style.fontSize = "1.1rem";
    headline.style.margin = "0 0 8px 0";
    panel.appendChild(headline);

    const list = document.createElement("ul");
    list.style.listStyle = "none";
    list.style.padding = "0";
    list.style.margin = "0 0 16px 0";

    const bullets = block.bullet_points || [];
    for (const bullet of bullets) {
      const item = document.createElement("li");
      item.style.display = "flex";
      item.style.alignItems = "flex-start";
      item.style.gap = "8px";
      item.style.marginBottom = "8px";

      const label = bullet.icon || "[INFO]";
      const img = document.createElement("img");
      img.src = chrome.runtime.getURL(iconSrc(label));
      img.alt = label;
      img.width = 20;
      img.height = 20;
      img.addEventListener("error", function onIconError() {
        img.removeEventListener("error", onIconError);
        const fallback = document.createElement("span");
        fallback.textContent = iconFallback(label);
        fallback.setAttribute("aria-label", label);
        img.replaceWith(fallback);
      });

      const text = document.createElement("span");
      text.textContent = bullet.text || "";

      item.appendChild(img);
      item.appendChild(text);
      list.appendChild(item);
    }

    panel.appendChild(list);
  }

  document.documentElement.appendChild(panel);
}

chrome.runtime.onMessage.addListener(function (message, _sender, sendResponse) {
  if (!message || !message.type) {
    return;
  }
  if (message.type === "extract-blocks") {
    sendResponse(extractBlocks());
    return;
  }
  if (message.type === "draw-hci") {
    drawHci(message.data);
    sendResponse({ ok: true });
  }
});
