# Frontend runtime (future)

This directory documents future browser-extension runtime entry points. It does not contain implementation files. The technology stack has not been selected.

## Planned entry points

### Content script

Runs in the page. It should:

- Start the interceptor in `dom/`
- Hand detected changes to `orchestration/`
- Apply reconstructed output through `components/`
- Restore original content when asked

It must not call the backend directly. HTTP belongs in `api/`.

### Extension background / service worker

Coordinates extension lifetime (install, tab events, cancellation of in-flight transforms). It may own the API client from `api/` if the content script should not hold network logic. It must not store page content, URLs, or medical information.

### Popup or settings UI (if needed)

Reads and writes presentation preferences from `preferences/` only (spacing, font size, icon display, show-original). It must not collect browsing history or medical profiles.

## Module connections

```text
content script
  → orchestration (detect → extract → chunk → call API → reject stale → reconstruct)
      → dom (interceptor, extractor, reconstructor, original-content store)
      → api (POST /api/v1/transform only)
      → components (presentation)
      → preferences (local presentation settings)

background / service worker
  → api (optional owner of network calls)
  → orchestration (cancellation / stale-result policy)

popup / settings
  → preferences
```
