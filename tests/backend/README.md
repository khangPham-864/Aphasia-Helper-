# Backend Tests

Automated tests for the FastAPI backend in `src/backend/`.
Owner: Ethan (Yiwen Pan)

## What these tests check

The backend sends page HTML to a language model and returns the simplified page. The model's output changes every run, so these tests do **not** check the model's output. They check our own code around the model: input validation, error handling, provider selection and prompt wiring.

The model's output quality is measured separately in `tests/tests-Ethan/LOS-Testing/`.

No test calls a real model. The API keys are cleared before the tests run, and the Gemini and OpenAI clients are replaced with small fakes. The tests use no tokens and need no internet.

| File | What it checks |
|---|---|
| `test_contracts.py` | Request rules: level must be 1–3, text cannot be empty, unknown fields are rejected |
| `test_service.py` | The service rejects empty input and empty model output |
| `test_errors.py` | Errors map to the right HTTP status (timeout 504, connection 503, other 500) and do not leak internal details |
| `test_api.py` | `/`, `/health` and `/simplify` end to end, including bad input, provider failures and CORS |
| `test_providers.py` | Provider factory, missing API keys, code-fence stripping, and the prompt sent to Gemini and OpenAI |
| `test_prompts.py` | Each level has its own rules and all levels include the shared rules |

## How to run

From the repo root:

```bash
pip install -r src/backend/requirements.txt
pip install -r tests/backend/requirements-dev.txt

pytest tests/backend
```

With coverage:

```bash
pytest tests/backend --cov=src/backend --cov-report=term-missing
```

## Results

72 tests, all passing. Line coverage of `src/backend/` is 98%. The full report is in `coverage-report.txt`.

The 4 uncovered lines are:
- `main.py` 29–31: the `if __name__ == "__main__"` block that starts the local dev server.
- `api/errors.py` 35–36: the fallback for when the `google-genai` library is not installed.

## Notes for the team

- **Missing API key returns 500.** If `GEMINI_API_KEY` is not set, `/simplify` returns "An unexpected error occurred". A 503 with a clearer message would help when setting up. The key name is not leaked.
- **`LLM_PROVIDER` is mostly unused.** The request field `provider` defaults to `"gemini"`, so the `LLM_PROVIDER` setting in `.env` only applies when the extension sends an empty provider.
- **Any client can choose the provider.** The request decides which model is used. That is fine for a prototype, but a public deployment should limit it on the server.
