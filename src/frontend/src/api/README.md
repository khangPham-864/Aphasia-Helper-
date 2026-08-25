# API client (future)

This is the only frontend area that communicates with the backend.

It must not contain DOM logic, HTML parsing, or UI rendering.

## Contract

- Call `POST /api/v1/transform` on the public gateway `http://localhost:8080`
- Serialize `TransformationRequest`
- Parse `TransformationResponse`
- Handle timeout, cancellation, and errors
- Do not send cookies, credentials, or `Authorization` headers
- Do not send raw HTML, URL paths, or query strings

`url_domain` is hostname-only (for example `mail.google.com`). Values containing `://`, `/`, `?`, or `#` are rejected.

Extra JSON fields are rejected (`extra="forbid"`).

## Request example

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

`element_type` must be one of: `heading`, `paragraph`, `list_item`, `link`, `button`, `image_alt`.

## Response example

Mock-provider shape. Live output uses the same fields.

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

Allowed `icon` values: `[INFO]`, `[WARNING]`, `[TIME]`, `[PERSON]`, `[LOCATION]`, `[ACTION]`, `[MONEY]`.
