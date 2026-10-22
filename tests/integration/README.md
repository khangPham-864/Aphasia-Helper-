# Integration Tests

These tests check that the parts of the system work **together**:

```text
Chrome extension  →  nginx gateway (localhost:8080)  →  backend (port 8000)  →  model
background.js        deployment/nginx.conf              src/backend/
```

The backend tests and the frontend tests each check one side. These tests check the joins between them. Each side can pass its own tests and still not work with the other: one extra field in the request, a wrong port or a timeout that is too short is enough.

## What is tested

**`test_extension_backend.py`** starts the real backend as a server (with the mock model) and sends requests over HTTP, built the same way `background.js` builds them.

- The fields the extension sends are exactly the fields the backend accepts. The backend rejects unknown fields, so this matters.
- The field the extension reads from the reply (`simplified`) is the field the backend returns.
- Levels 1–3 work end to end.
- The largest page the extension will send (250,000 characters, with non-English text) comes back complete.
- Bad requests get an error status, which the extension shows as an error, never as a blank page.
- The extension's origin passes the CORS check, and the server keeps no state between requests.

**`test_deployment_config.py`** reads the settings files and checks that they match:

- The URL in `background.js` is allowed in `manifest.json`.
- That port is the gateway port in `docker-compose.yaml`.
- nginx forwards to the port the backend listens on (`Dockerfile`).
- nginx accepts a request as large as the biggest page the extension sends.
- nginx waits longer than the model timeout, so users get the backend's own timeout message.
- `.env` is in `.gitignore`.

No test calls a real model. The API keys are cleared and the mock provider is used, so no tokens are spent.

## How to run

From the repo root:

```bash
pip install -r src/backend/requirements.txt
pip install -r tests/integration/requirements.txt

pytest tests/integration
```

Run each folder on its own (`pytest tests/backend`, then `pytest tests/integration`). Each has its own setup.

### Optional: the full stack in Docker

One test goes through nginx with the real containers. It is skipped unless you turn it on:

```bash
docker compose up --build -d
RUN_DOCKER_TESTS=1 pytest tests/integration -m docker
docker compose down
```

## Results

22 tests passing; the Docker test is skipped by default.

To check that the tests really catch problems, two breaks were made on purpose and then undone:
- Adding a `url` field to the extension's request made 4 tests fail.
- Lowering the nginx timeout below the model timeout made 1 test fail.
