# Frontend

This folder contains the Chrome extension and the Python API client that talks to the backend.

- `DemoProgram.py` is the live local frontend API client. It exposes `POST http://127.0.0.1:8765/transform`, which calls `transform_blocks()` and posts JSON to the public nginx gateway at `http://localhost:8080/api/v1/transform`.
- `ChromeExtension/` is DOM + HCI: extract visible text, POST to DemoProgram, draw structured JSON.

See [ChromeExtension/README.md](ChromeExtension/README.md) for extension structure, behaviours, and JSON examples.

Do not point clients at backend container port `8000` unless you are deliberately bypassing nginx.

Do not embed API keys in frontend or extension code.

## Expected extension data flow

```text
detect page / DOM change
  → extract semantic source blocks
  → POST http://127.0.0.1:8765/transform (DemoProgram / transform_blocks)
  → DemoProgram POST /api/v1/transform on the gateway
  → reconstruct with predefined components
```

## Backend contract

- Request: `TransformationRequest` — cleaned `blocks` plus optional hostname-only `url_domain`
- Response: `TransformationResponse` — transformed `blocks` and `compliance_passed`
- Public gateway entry: `http://localhost:8080`
- Extension fetch target: `http://127.0.0.1:8765/transform` (never `:8080` from JavaScript)
