# Backend Architecture and LLM Provider Setup

This guide has two purposes:

1. Document the backend architecture that is live now.
2. Add OpenAI to that architecture without using the obsolete `providers/llm/` path.

The live runtime imports providers from `src/backend/llm/`. The old
`src/backend/providers/llm/` folder and `prompts/simplification.py` are leftovers
and must not be used for new integration work.

---

# Part I — Current Live Backend

## 1. Live structure

Runtime imports go through `llm/`, not `providers/`. `main.py` only creates the
FastAPI app, configures CORS, and includes routers.

~~~text
src/backend/
├── main.py                      # FastAPI app, CORS, and routers
├── core/
│   └── config.py                # Reads .env: LLM_PROVIDER and GEMINI_*
├── llm/                         # Live provider layer used by /simplify
│   ├── __init__.py              # Factory: get_llm_provider()
│   ├── base.py                  # Protocol: async simplify(html, level=2) -> str
│   ├── mock.py                  # Returns HTML unchanged
│   └── gemini.py                # Google GenAI provider; uses prompts.py
├── prompts.py                   # HTML_RULES_1 / _2 / _3, RULES_BY_LEVEL, HTML_USER_PROMPT_TEMPLATE
├── contracts/
│   └── simplification.py        # { text, level } input -> { simplified } output
├── services/
│   └── simplification_service.py
├── api/
│   ├── errors.py                # TransformationError and map_exception()
│   └── routes/
│       ├── health.py            # GET / and GET /health
│       └── simplify.py          # POST /simplify
├── Dockerfile                   # Runs Uvicorn on port 8000
└── requirements.txt             # Backend Python dependencies
~~~

### Public HTTP surface

| Method | Path | Role |
| --- | --- | --- |
| `GET` | `/` | Returns the same payload as the health endpoint |
| `GET` | `/health` | Used by the Compose healthcheck; does not call an LLM |
| `POST` | `/simplify` | Accepts `{ "text": "<html>", "level": 1 \| 2 \| 3 }` and returns `{ "simplified": "<html>" }` |

The request contract uses `extra="forbid"` and requires `text` to have a minimum
length of one character. `level` is optional and defaults to `2`; values outside
`1`–`3` fail validation. Failures return a non-200 response with
`{ "detail": "..." }`. The API must never return HTTP 200 with an `[error]`
string inside `simplified`.

### Leftover code that is not on the live path

- `providers/llm/` contains an old factory and still mentions OpenAI.
- `prompts/simplification.py` belongs to the old structure.
- `src/backend/README.md` describes an OpenAI plus `providers/llm/` design that
  does not match the live code.
- Compose currently does not pass `OPENAI_*` variables.
- The current `requirements.txt` contains `google-genai` but not `openai`.

---

## 2. End-to-end request workflow

~~~text
Extension popup click
  -> content.js reads document.body.innerHTML
  -> background.js sends POST http://localhost:8080/simplify
       body: { "text": "<html...>", "level": 1|2|3 }

Nginx gateway
  host port 8080 -> gateway container port 80
  -> proxy_pass http://backend:8000

FastAPI backend
  -> CORS
  -> Pydantic SimplifyRequest validation
  -> SimplificationService.simplify()
       -> require input text to be non-empty
       -> provider.simplify(html, level)
       -> require provider output to be non-empty
  -> SimplifyResponse { "simplified": "<html>" }
     or HTTPException produced by map_exception()
~~~

Nginx uses `backend:8000` because `backend` is the Docker service name. Inside
the gateway container, `localhost` would refer to the gateway itself, not the
FastAPI container.

The FastAPI CORS configuration allows all origins and does not allow
credentials.

### Service checks

`SimplificationService.simplify()` performs these checks:

1. Reject empty input with HTTP 400 if it somehow reaches the service.
2. Call the selected provider:
   - Mock returns the HTML unchanged.
   - Gemini rewrites the HTML.
3. Reject empty provider output with HTTP 503.
4. Return `SimplifyResponse` when successful.

### Provider lifetime

The provider is created once when `api/routes/simplify.py` is imported:

~~~python
_simplification_service = SimplificationService(
    get_llm_provider()
)
~~~

It is not recreated for every request. If `LLM_PROVIDER=gemini` and the Gemini
key is missing, application startup fails before the first POST request.

---

## 3. Environment configuration and model selection

`core/config.py` is the only place that reads the environment. It does not call
a model.

~~~python
import os

from dotenv import load_dotenv


load_dotenv()


LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock").strip().lower()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash",
).strip()
~~~

`load_dotenv()` reads `src/backend/.env` when Uvicorn is started from that
folder. Docker uses the repository-root `.env` for Compose interpolation and
then injects the resolved values into the backend container.

### Factory: `llm/__init__.py`

~~~text
LLM_PROVIDER=mock     -> MockLLMProvider()          # Default; no key
LLM_PROVIDER=gemini   -> GeminiLLMProvider(key, model)
anything else         -> RuntimeError at startup
~~~

Both providers implement the same method:

~~~python
async def simplify(self, html: str, level: int = 2) -> str:
~~~

| Provider | Behaviour |
| --- | --- |
| **mock** | Returns the input HTML unchanged. It ignores `level`. It does not use the network. |
| **gemini** | Requires `GEMINI_API_KEY`. It creates a `google.genai.Client` with a 240-second HTTP timeout, formats `RULES_BY_LEVEL[level]` into `HTML_USER_PROMPT_TEMPLATE`, calls `aio.models.generate_content`, and removes optional HTML code fences. The default model is `gemini-3.5-flash`. |

The service never branches on the provider name. It only calls:

~~~python
await self._provider.simplify(html, level)
~~~

### How environment values reach the container

`docker-compose.yaml` currently passes:

~~~yaml
environment:
  LLM_PROVIDER: ${LLM_PROVIDER:-mock}
  GEMINI_API_KEY: ${GEMINI_API_KEY:-}
  GEMINI_MODEL: ${GEMINI_MODEL:-}
~~~

The Docker configuration flow is:

~~~text
Repository-root .env
  -> Compose interpolation
  -> Backend container environment
  -> core/config.py
  -> get_llm_provider()
  -> SimplificationService
~~~

For local execution:

~~~powershell
cd src/backend
python -m uvicorn main:app --port 8000
~~~

That path reads `src/backend/.env` instead.

There is no live OpenAI path before Part II is implemented. The current live
factory supports only `mock` and `gemini`.

---

## 4. Ports at every hop

There are two different 80xx ports. The extension must use host port **8080**.
Host port **8000 is not published** by Compose.

| Location | Port | Meaning |
| --- | --- | --- |
| `src/backend/Dockerfile` `CMD` | **8000** | Uvicorn listens on `0.0.0.0` inside the backend image |
| `src/backend/main.py` `__main__` | **8000** | Local reload server on `127.0.0.1` |
| `docker-compose.yaml` `backend.expose` | **8000** | Available only on the Compose network |
| `docker-compose.yaml` backend healthcheck | **8000** | Calls `/health` from inside the backend container |
| `deployment/nginx.conf` `listen` | **80** | Nginx listens inside the gateway container |
| `deployment/nginx.conf` `proxy_pass` | **backend:8000** | Uses the Docker DNS service name, not localhost |
| `docker-compose.yaml` `gateway.ports` | **8080:80** | Maps host port 8080 to Nginx port 80 |
| `background.js` and `manifest.json` | **8080** | Use `http://localhost:8080/simplify` |

### Full port flow

~~~text
Host machine
  Chrome extension or curl
  -> localhost:8080

Docker network
  gateway container:80
  -> proxy_pass http://backend:8000
  -> backend container:8000

Backend healthcheck
  -> http://127.0.0.1:8000/health
     from inside the backend container

Local debugging without Docker
  -> http://127.0.0.1:8000
  -> debug-only because the extension still expects port 8080
~~~

### Nginx settings that matter

- `client_max_body_size 16m` supports whole-page HTML.
- `proxy_connect_timeout 5s` requires the backend to accept the connection
  quickly.
- `proxy_send_timeout 300s` and `proxy_read_timeout 300s` are longer than the
  Gemini client's 240-second timeout. This allows FastAPI to map a provider
  timeout to HTTP 504 before Nginx cuts off the request.
- `access_log off` avoids storing normal request-access logs.
- The gateway starts only after the backend becomes healthy through Compose
  `depends_on` and the healthcheck.

---

## 5. Layered error handling

Errors are handled by the layer where they occur.

### Layer 1: Nginx, before FastAPI

~~~text
Backend unavailable or connection failure -> 502
Connection takes longer than 5 seconds    -> 502 or 504
Response takes longer than 300 seconds    -> 504
Request body is larger than 16 MiB        -> 413
~~~

### Layer 2: FastAPI and Pydantic, before the route body

Missing or empty `text` and unexpected JSON fields return:

~~~text
422 Unprocessable Entity
{ "detail": [ ...validation errors... ] }
~~~

`map_exception()` is not called because the route body never starts.

### Layer 3: `SimplificationService`

~~~text
Empty text that reaches the service -> TransformationError 400
Empty model output                  -> TransformationError 503
                                       "Model response violated schema guardrails."
~~~

### Layer 4: Route `try/except`

Any other exception is passed to `map_exception()`. The backend logs the
exception type and message without logging the page HTML, then raises an
`HTTPException` with a stable client-facing `detail` value.

### `map_exception()` status mapping

| Condition | HTTP | Client `detail` |
| --- | ---: | --- |
| `TransformationError` | Its own status code | Its own `detail` |
| Timeout: `TimeoutError`, class name containing `Timeout`, or message containing `"timeout"` | **504** | `"The transformation provider timed out."` |
| Connection: `APIConnectionError`, `ConnectError`, or message containing `"connect"` or `"unreachable"` | **503** | `"The transformation provider could not be reached."` |
| `google.genai.errors.APIError` | **503** | `"The transformation provider returned an unusable response."` |
| Everything else | **500** | `"An unexpected error occurred while reshaping the text."` |

A missing Gemini key or unsupported `LLM_PROVIDER` normally does not reach
`map_exception()`. Provider construction happens at import time, so either
problem stops application startup.

The extension does not display the backend `detail`. On failure
`background.js` returns `{ "simplified": null, "status": <code> }`. The side
panel maps that code to one sentence:

- `0` (`fetch` threw) or **502** (nginx cannot reach the backend) → `Cannot connect. Try later.`
- **503**, **504**, **500**, and rare **400** / **422** → `Cannot make words easier. Try later.`
- No tab, or no content script → `Cannot read this page. Open another page.`

The app does not emit **502**. Nginx already uses **502** when the backend
container is down. Gemini `APIError` (quota, high demand, `503 UNAVAILABLE`)
and a blank model reply are both **503**, so they share the second sentence.
Docker `Simplification error:` still names the Python exception.

---

## 6. Current architecture in one picture

~~~mermaid
flowchart TD
    A["Root .env for Docker<br/>backend .env for local Uvicorn"] --> B["core/config.py"]
    B --> C["llm.get_llm_provider()"]
    C --> D["Mock: echo HTML"]
    C --> E["Gemini: GenAI client, 240s"]
    F["Chrome extension<br/>POST localhost:8080/simplify"] --> G["Nginx gateway :80"]
    G --> H["FastAPI backend :8000"]
    H --> I["Pydantic request validation"]
    I --> J["SimplificationService"]
    J --> C
~~~

---

# Part II — Add OpenAI to the Live Provider Layer

The OpenAI implementation must be added to `src/backend/llm/` so that
`POST /simplify` can reach it. Do not add the new implementation to the old
`providers/llm/` directory.

After this change, the live factory will support:

~~~text
LLM_PROVIDER=mock     -> MockLLMProvider
LLM_PROVIDER=gemini   -> GeminiLLMProvider
LLM_PROVIDER=openai   -> OpenAILLMProvider
~~~

## Step 1: Add the dependency

Update `src/backend/requirements.txt`:

~~~text
fastapi>=0.110.0
uvicorn[standard]>=0.28.0
pydantic>=2.6.0
google-genai>=1.0.0
openai
python-dotenv>=1.0.1
~~~

## Step 2: Extend `core/config.py`

Replace it with:

~~~python
import os

from dotenv import load_dotenv


load_dotenv()


# Selects which provider implementation will be created.
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock").strip().lower()


# Gemini configuration.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash",
).strip()


# OpenAI configuration.
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-4o-mini",
).strip()
~~~

This file does not call an LLM. It only reads configuration.

## Step 3: Create `llm/openai.py`

~~~python
import re

from openai import AsyncOpenAI

from prompts import (
    HTML_RULES,
    HTML_USER_PROMPT_TEMPLATE,
)


def strip_code_fence(text: str) -> str:
    match = re.match(
        r"^```(?:html)?\s*\n(.*)\n```$",
        text.strip(),
        re.DOTALL,
    )
    return match.group(1).strip() if match else text.strip()


class OpenAILLMProvider:
    def __init__(
        self,
        api_key: str | None,
        model: str,
    ):
        if not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is not set in environment variables."
            )

        self._model = model
        self._client = AsyncOpenAI(api_key=api_key)

    async def simplify(self, html: str) -> str:
        prompt = HTML_USER_PROMPT_TEMPLATE.format(
            rules=HTML_RULES,
            content=html,
        )

        response = await self._client.responses.create(
            model=self._model,
            input=prompt,
        )

        return strip_code_fence(response.output_text or "")
~~~

The important part is that OpenAI implements the same method as Mock and
Gemini:

~~~python
async def simplify(self, html: str) -> str:
~~~

That shared interface lets `SimplificationService` use any provider without
knowing which provider was selected.

## Step 4: Add OpenAI to the live factory

Update `llm/__init__.py`:

~~~python
from core.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    LLM_PROVIDER,
    OPENAI_API_KEY,
    OPENAI_MODEL,
)
from llm.base import LLMProvider
from llm.gemini import GeminiLLMProvider
from llm.mock import MockLLMProvider
from llm.openai import OpenAILLMProvider


def get_llm_provider() -> LLMProvider:
    if LLM_PROVIDER == "mock":
        return MockLLMProvider()

    if LLM_PROVIDER == "gemini":
        return GeminiLLMProvider(
            api_key=GEMINI_API_KEY,
            model=GEMINI_MODEL,
        )

    if LLM_PROVIDER == "openai":
        return OpenAILLMProvider(
            api_key=OPENAI_API_KEY,
            model=OPENAI_MODEL,
        )

    raise RuntimeError(
        f"Unsupported LLM_PROVIDER: {LLM_PROVIDER}"
    )
~~~

Now the selected environment value decides which live provider is created:

~~~text
LLM_PROVIDER=mock     -> MockLLMProvider
LLM_PROVIDER=gemini   -> GeminiLLMProvider
LLM_PROVIDER=openai   -> OpenAILLMProvider
~~~

If `LLM_PROVIDER=openai` but `OPENAI_API_KEY` is missing, the process fails
during startup because the provider is created at import time.

### OpenAI error-mapping note

The current generic error mapping recognises timeout and connection failures by
their exception class names or messages. Other OpenAI API errors may fall
through to HTTP 500 unless `api/errors.py` explicitly maps the relevant OpenAI
exception classes. This does not produce HTTP 200; it still follows the public
`{ "detail": "..." }` error contract.

## Step 5: Pass all configuration through Docker

Update the backend `environment` section in `docker-compose.yaml`:

~~~yaml
environment:
  LLM_PROVIDER: ${LLM_PROVIDER:-mock}

  GEMINI_API_KEY: ${GEMINI_API_KEY:-}
  GEMINI_MODEL: ${GEMINI_MODEL:-gemini-3.5-flash}

  OPENAI_API_KEY: ${OPENAI_API_KEY:-}
  OPENAI_MODEL: ${OPENAI_MODEL:-gpt-4o-mini}
~~~

This preserves a `GEMINI_MODEL` value supplied by the repository-root `.env`
and provides a usable default when that value is missing.

## Step 6: Configure the repository-root `.env` for Docker

### OpenAI

~~~dotenv
LLM_PROVIDER=openai
OPENAI_API_KEY=your-openai-key
OPENAI_MODEL=gpt-4o-mini
~~~

### Gemini

~~~dotenv
LLM_PROVIDER=gemini
GEMINI_API_KEY=your-gemini-key
GEMINI_MODEL=gemini-3.5-flash
~~~

### Mock

~~~dotenv
LLM_PROVIDER=mock
~~~

Only the selected provider's API key is required.

## Step 7: Configure `src/backend/.env` for direct Python

Use this file only when running the backend directly:

~~~powershell
cd src/backend
python -m uvicorn main:app --port 8000
~~~

Example `src/backend/.env` for OpenAI:

~~~dotenv
LLM_PROVIDER=openai
OPENAI_API_KEY=your-openai-key
OPENAI_MODEL=gpt-4o-mini
~~~

Do not keep a secret in `src/backend/.env` when building Docker unless
`src/backend/.dockerignore` excludes it. The current Dockerfile contains:

~~~dockerfile
COPY . .
~~~

Without an exclusion, Docker can copy `src/backend/.env` into the image.

## Step 8: Test through Docker

From the repository root:

~~~powershell
docker compose up --build
~~~

Then test through the public gateway port:

~~~powershell
curl.exe http://127.0.0.1:8080/simplify `
  -H "Content-Type: application/json" `
  -d '{\"text\":\"<p>This is a complicated sentence.</p>\"}'
~~~

Omitted `level` defaults to `2`. Explicit intensity:

~~~powershell
curl.exe http://127.0.0.1:8080/simplify `
  -H "Content-Type: application/json" `
  -d '{\"text\":\"<p>This is a complicated sentence.</p>\",\"level\":3}'
~~~

Expected response shape:

~~~json
{
  "simplified": "<p>...</p>"
}
~~~

The exact simplified HTML depends on the selected provider:

- `mock` should return the original paragraph unchanged.
- `gemini` should return Gemini-generated simplified HTML.
- `openai` should return OpenAI-generated simplified HTML.

## Step 9: Clean up the obsolete path

After the live `llm/` implementation works and no runtime imports depend on the
old path:

1. Remove or archive `providers/llm/`.
2. Remove `prompts/simplification.py` if nothing imports it.
3. Update `src/backend/README.md` so it documents `llm/` and all supported
   providers.
4. Confirm that new code imports `from llm...` and `from prompts import...`,
   not `from providers.llm...` or `from prompts.simplification...`.

Do this cleanup only after checking imports so unrelated work is not removed.

---

## Final verification checklist

- [ ] `LLM_PROVIDER=mock` starts without an API key.
- [ ] Mock returns the input HTML unchanged through port 8080.
- [ ] `LLM_PROVIDER=gemini` uses the configured Gemini key and model.
- [ ] Gemini startup fails clearly when its selected key is missing.
- [ ] `LLM_PROVIDER=openai` uses the configured OpenAI key and model.
- [ ] OpenAI startup fails clearly when its selected key is missing.
- [ ] `POST http://localhost:8080/simplify` returns the
      `{ "simplified": "..." }` response shape.
- [ ] Invalid request bodies return a non-200 response.
- [ ] Empty provider output returns HTTP 503.
- [ ] The extension uses port 8080, not port 8000.
- [ ] Host port 8000 remains unpublished in Docker Compose.
- [ ] No page HTML is written to application or Nginx access logs.
- [ ] Active runtime code no longer imports the obsolete provider path.
