# Chrome extension (DOM + HCI)

This folder is the browser extension. It extracts visible page text and draws aphasia-friendly structure. It does not call FastAPI.

The API client is `../DemoProgram.py`. The extension POSTs JSON to that client; DemoProgram posts to the gateway.

```text
extract visible text
  → popup POST http://127.0.0.1:8765/transform
  → DemoProgram.transform_blocks()
  → POST http://localhost:8080/api/v1/transform
  → draw headline + icon + bullet text
```

Full interceptor, chunking, stale-result rejection, and original-text restore are not in this hop.

## Structure

| File | Role |
| --- | --- |
| `manifest.json` | `host_permissions` for `8765` only; `activeTab` + `scripting`; `content_scripts` → `content.js`; popup `hello.html` |
| `hello.html` | Simplify trigger (`#simplifyBtn`, `#result`) |
| `popup.js` | `fetch` `http://127.0.0.1:8765/transform`; never `:8080` |
| `content.js` | Extract visible text; draw HCI |
| `icon.png` | Toolbar icon |
| `icons/` | HCI pictures (`[TIME]` → clock, plus `[DEFINITION]`) |

Do not add `http://localhost:8080/*` host permissions. Do not import `.py`. Do not use native messaging.

## Behaviours

### Extract (`content.js`)

Build `SourceBlock`s from **visible text**, not raw HTML:

- `block_id`: unique (`block-1`, `block-2`, …)
- `element_type`: only `heading`, `paragraph`, `list_item`, `link`, `button`, `image_alt`
- `text`: cleaned visible text, min length 1
- `url_domain`: `location.hostname` only (no scheme, path, or query)

Skip `script`, `style`, `noscript`, and hidden elements. Do not forward cookies, credentials, URL paths, or `Authorization` headers.

### Fetch (`popup.js`)

The popup owns HTTP. The content script must not call FastAPI or DemoProgram.

```text
extension → POST http://127.0.0.1:8765/transform → DemoProgram.transform_blocks() → gateway POST http://localhost:8080/api/v1/transform
```

Do not `fetch("http://localhost:8080/...")`. Do not embed API keys.

### Draw (`content.js`)

The LLM supplies JSON; this extension controls presentation. Draw `headline`, then each bullet as icon + `bullet.text`. Use DOM APIs (`createElement`, `textContent`). Do not insert LLM-generated HTML.

Approved icons: `[INFO]`, `[WARNING]`, `[TIME]`, `[PERSON]`, `[LOCATION]`, `[ACTION]`, `[MONEY]`, `[DEFINITION]`. Unknown icons fall back to `[INFO]`. `[TIME]` maps to `icons/clock.svg`.

### Privacy

Do not send cookies, credentials, or API keys. Do not log page content. Do not store medical profiles, browsing history, or URLs.

## JSON contract

`url_domain` is hostname-only (for example `mail.google.com`). Values containing `://`, `/`, `?`, or `#` are rejected. Extra JSON fields are rejected (`extra="forbid"`).

Request:

```json
{
  "url_domain": "mail.google.com",
  "blocks": [
    {
      "block_id": "block-1",
      "element_type": "paragraph",
      "text": "Your appointment is at 3pm on Tuesday."
    }
  ]
}
```

Response (mock-provider shape; live output uses the same fields):

```json
{
  "blocks": [
    {
      "block_id": "block-1",
      "headline": "Integration Test",
      "bullet_points": [
        {
          "icon": "[INFO]",
          "text": "Your appointment is at 3pm on Tuesday."
        }
      ],
      "key_entities": []
    }
  ],
  "compliance_passed": true
}
```

Allowed `icon` values: `[INFO]`, `[WARNING]`, `[TIME]`, `[PERSON]`, `[LOCATION]`, `[ACTION]`, `[MONEY]`, `[DEFINITION]`.
