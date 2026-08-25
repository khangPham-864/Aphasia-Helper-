# Orchestration (future)

This layer is the controller. It coordinates other modules. It must not contain low-level DOM extraction or HTTP client details.

## Flow

```text
detect → extract → chunk → call API → reject stale results → reconstruct
```

- **detect** — `dom/` interceptor
- **extract** — `dom/` extractor (`SourceBlock`s)
- **chunk** — split work to match the backend request contract
- **call API** — `api/` client only
- **reject stale results** — ignore responses that no longer match the current page or a cancelled request
- **reconstruct** — `dom/` reconstructor using `components/`

Orchestration must not log or store page content, URLs, or transformed text.
