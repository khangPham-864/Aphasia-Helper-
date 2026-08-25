# Frontend

This folder will contain the browser extension.

The technology stack has not been selected. Do not add TypeScript, JavaScript, or frontend build configuration until the team decides.

## Current client

`DemoProgram.py` is currently only an API smoke-test client. It posts JSON to the public nginx gateway at `http://localhost:8080/api/v1/transform`. It is not the extension.

Do not point clients at backend container port `8000` unless you are deliberately bypassing nginx.

Do not embed API keys in frontend or extension code.

## Expected extension data flow

```text
detect page / DOM change
  → extract semantic source blocks
  → chunk
  → POST /api/v1/transform (via the future API client)
  → reject stale results
  → reconstruct with predefined components
```

## Backend contract

- Request: `TransformationRequest` — cleaned `blocks` plus optional hostname-only `url_domain`
- Response: `TransformationResponse` — transformed `blocks` and `compliance_passed`
- Public entry: `http://localhost:8080`

See `src/api/README.md` for language-neutral JSON examples.
