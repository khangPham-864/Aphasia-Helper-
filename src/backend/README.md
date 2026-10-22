# Backend

FastAPI service that rewrites webpage HTML into aphasia-friendly HTML. It does not store the page. The Chrome extension calls it through `http://localhost:8080/simplify`. How to start Docker or local Uvicorn is in the [root README](../../README.md).

Live providers live in `src/backend/llm/`. Prompts live in `src/backend/prompts.py`.

---

## Structure

```text
src/backend/
├── main.py                      # FastAPI app, CORS, routers
├── core/
│   └── config.py                # Reads .env: LLM_PROVIDER, GEMINI_*, OPENAI_*
├── llm/
│   ├── __init__.py              # get_llm_provider(provider_name)
│   ├── base.py                  # Protocol: async simplify(html, level=2) -> str
│   ├── mock.py                  # Returns HTML unchanged
│   ├── gemini.py                # Google GenAI
│   └── openai.py                # OpenAI chat completions
├── prompts.py                   # HTML_RULES_1 / _2 / _3, RULES_BY_LEVEL
├── contracts/
│   └── simplification.py        # SimplifyRequest -> SimplifyResponse
├── services/
│   └── simplification_service.py
├── api/
│   ├── errors.py                # TransformationError and map_exception()
│   └── routes/
│       ├── health.py            # GET / and GET /health
│       └── simplify.py          # POST /simplify
├── Dockerfile                   # Uvicorn on container port 8000
└── requirements.txt
```

## HTTP API

| Method | Path | Role |
| --- | --- | --- |
| `GET` | `/` | Same payload as `/health` |
| `GET` | `/health` | Compose healthcheck. Does not call a model. |
| `POST` | `/simplify` | Rewrites HTML and returns `{ "simplified": "<html>" }` |

Health body:

```json
{ "status": "ok", "mode": "stateless" }
```

`POST /simplify` request (`extra="forbid"`):

| Field | Rule |
| --- | --- |
| `text` | Required. At least one character. The extension sends `document.body.innerHTML`. |
| `level` | Optional. Integer `1`–`3`, default `2`. `1` is Simple (most simplified). `3` is Complex (least simplified). |
| `provider` | Optional. Default **`gemini`**. Also accepts `openai`, `gpt`, and `mock`. Anything else is HTTP 400. |

A missing `provider` field becomes `gemini`. It does not fall through to `LLM_PROVIDER`. `LLM_PROVIDER` (default `mock`) is used only when `get_llm_provider()` is called with an empty name. The extension always sends `gemini` or `openai`. `"provider": "mock"` is for curl.

Success:

```json
{ "simplified": "<p>...</p>" }
```

Failures are non-200 and use `{ "detail": "..." }`. The API does not return HTTP 200 with an error string inside `simplified`.

Example, from a second terminal while the server is on port 8080:

```powershell
curl.exe http://127.0.0.1:8080/simplify `
  -H "Content-Type: application/json" `
  -d "{\"text\":\"<p>This is a complicated sentence.</p>\",\"level\":2,\"provider\":\"mock\"}"
```

`mock` returns the input HTML. `gemini` and `openai` return model HTML.

---

## Request path

```text
POST /simplify
  -> CORS
  -> Pydantic SimplifyRequest
  -> get_llm_provider(payload.provider)     # cached, see below
  -> SimplificationService(provider).simplify(payload)
       -> reject empty text (HTTP 400)
       -> provider.simplify(html, level)
       -> reject empty model output (HTTP 503)
  -> SimplifyResponse
     or HTTPException from map_exception()
```

`simplify.py` builds the provider and the service on each request. `get_llm_provider()` is wrapped in `@lru_cache(maxsize=4)`, so each provider name keeps one client. A missing API key does not stop process startup. The first request for that provider raises `RuntimeError`, and `map_exception()` turns it into HTTP 500.

```text
mock              -> MockLLMProvider()
gemini            -> GeminiLLMProvider(GEMINI_API_KEY, GEMINI_MODEL)
openai or gpt     -> OpenAILLMProvider(OPENAI_API_KEY, OPENAI_MODEL)
anything else     -> TransformationError 400
```

| Provider | Behaviour |
| --- | --- |
| **mock** | Returns the input HTML. Ignores `level`. No network, no key. |
| **gemini** | Requires `GEMINI_API_KEY`. Default model `gemini-3.5-flash`. `google.genai` client with a 240-second timeout. Fills `RULES_BY_LEVEL[level]` into `HTML_USER_PROMPT_TEMPLATE`, calls `aio.models.generate_content`, and strips an optional HTML code fence. |
| **openai** | Requires `OPENAI_API_KEY`. Default model `gpt-4o-mini`. `AsyncOpenAI` chat completions, `temperature=0.1`, same prompt and fence stripping as Gemini. |

`SimplificationService` only calls `await self._provider.simplify(html, level)`.

CORS allows every origin, allows `GET`, `POST`, and `OPTIONS`, allows the `Content-Type` header, and does not allow credentials.

```mermaid
flowchart TD
    A["POST /simplify<br/>text, level, provider"] --> B["Pydantic validation"]
    B --> C["get_llm_provider(provider)"]
    C --> D["mock: echo HTML"]
    C --> E["gemini: GenAI, 240s"]
    C --> F["openai: chat completions"]
    D --> G["SimplificationService"]
    E --> G
    F --> G
    G --> H["{ simplified }"]
```

---

## Environment

`core/config.py` is the only module that reads the environment. It does not call a model.

| Variable | Default | Used by |
| --- | --- | --- |
| `LLM_PROVIDER` | `mock` | Fallback when the provider name passed to the factory is empty |
| `GEMINI_API_KEY` | unset | `gemini` |
| `GEMINI_MODEL` | `gemini-3.5-flash` | `gemini` |
| `OPENAI_API_KEY` | unset | `openai` / `gpt` |
| `OPENAI_MODEL` | `gpt-4o-mini` | `openai` / `gpt` |

Docker Compose loads the repository-root `.env` with `env_file` on the backend service. There is no `environment:` block. Local Uvicorn, started in `src/backend`, reads `src/backend/.env` through `load_dotenv()`.

Put secrets for Docker in the repository-root `.env`. The Dockerfile copies the backend folder with `COPY . .`, and there is no `src/backend/.dockerignore`, so a `src/backend/.env` sitting next to the code can be baked into the image.

---

## Ports

The extension uses host port **8080**. Compose does not publish host port **8000**.

| Location | Port | Meaning |
| --- | --- | --- |
| `Dockerfile` `CMD` | **8000** | Uvicorn inside the backend image |
| `main.py` `__main__` | **8000** | `python main.py` on `127.0.0.1`. The extension does not call this port. |
| `docker-compose.yaml` `backend.expose` | **8000** | Compose network only |
| Backend healthcheck | **8000** | `http://127.0.0.1:8000/health` inside the backend container |
| `deployment/nginx.conf` `listen` | **80** | Nginx inside the gateway container |
| `nginx.conf` `proxy_pass` | **backend:8000** | Docker DNS name `backend`, not localhost |
| `gateway.ports` | **8080:80** | Public entry |
| `background.js` | **8080** | `http://localhost:8080/simplify` |

For extension testing without Docker, start Uvicorn on **8080** from `src/backend`:

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8080 --reload
```

Nginx settings that affect this API:

- `client_max_body_size 16m` accepts a whole page body.
- `proxy_connect_timeout 5s`.
- `proxy_send_timeout 300s` and `proxy_read_timeout 300s` are longer than the Gemini client's 240-second timeout, so FastAPI can return 504 before Nginx closes the request.
- `access_log off`.
- The gateway waits until the backend healthcheck passes (`depends_on`).

`backend:8000` is the Compose service name. Inside the gateway container, `localhost` is the gateway itself.

---

## Errors

### Nginx, before FastAPI

| Condition | HTTP |
| --- | --- |
| Backend down or connection refused | 502 |
| Connect slower than 5 seconds | 502 or 504 |
| Response slower than 300 seconds | 504 |
| Body larger than 16 MiB | 413 |

### Pydantic, before the route body

Missing `text`, empty `text`, `level` outside `1`–`3`, or unexpected JSON fields:

```text
422 Unprocessable Entity
{ "detail": [ ...validation errors... ] }
```

`map_exception()` is not called.

### SimplificationService

| Condition | HTTP | `detail` |
| --- | ---: | --- |
| Empty text that reaches the service | 400 | `No HTML provided for simplification.` |
| Empty model output | 503 | `Model response violated schema guardrails.` |

### map_exception()

The route logs the exception type and message. It does not log the page HTML. The client receives a stable `detail` string.

| Condition | HTTP | Client `detail` |
| --- | ---: | --- |
| `TransformationError` | Its own status | Its own `detail` |
| Timeout (`TimeoutError`, class name containing `Timeout`, or message containing `timeout`) | **504** | `The transformation provider timed out.` |
| Connection (`APIConnectionError`, `ConnectError`, or message containing `connect` or `unreachable`) | **503** | `The transformation provider could not be reached.` |
| `google.genai.errors.APIError` | **503** | `The transformation provider returned an unusable response.` |
| Everything else, including a missing API key and other OpenAI API errors | **500** | `An unexpected error occurred while reshaping the text.` |

The extension does not show `detail`. `background.js` returns `{ "simplified": null, "status": <code> }`, and the side panel maps that code to one sentence. See [Frontend](../frontend/README.md).

---

## Checks

- [ ] `provider: "mock"` returns the input HTML and does not need a key.
- [ ] `provider: "gemini"` uses `GEMINI_API_KEY` and `GEMINI_MODEL`.
- [ ] `provider: "openai"` uses `OPENAI_API_KEY` and `OPENAI_MODEL`.
- [ ] A missing key for the requested provider returns HTTP 500 on that request. The process still starts.
- [ ] An unknown `provider` returns HTTP 400.
- [ ] A body that omits `provider` uses Gemini.
- [ ] Invalid JSON returns a non-200 response.
- [ ] Empty model output returns HTTP 503.
- [ ] The extension uses port 8080. Compose does not publish port 8000.
- [ ] Application logs and Nginx access logs do not contain page HTML.
