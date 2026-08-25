# DOM (future)

This module turns the page into semantic source blocks and puts transformed data back on the page. It must not call the backend.

## Responsibilities

1. **Interceptor** — detects page load and DOM changes.
2. **Extractor** — converts DOM content into semantic `SourceBlock`s (`block_id`, `element_type`, cleaned `text`).
3. **Reconstructor** — renders transformed blocks safely through predefined components in `components/`.
4. **Original-content store** — keeps unmodified page content so the original page can be restored.

## Prohibited

- Sending raw HTML to the backend
- Inserting LLM-generated HTML
- Forwarding cookies, credentials, or URL paths
- Scraping more than cleaned blocks and an optional hostname
