# Backend tests

## Protocol

**Purpose.** This suite exists so a bad page request dies before a model call, a failed model call becomes one stable HTTP error, and the mock provider gives the same HTML back. That is what lets the extension show a sentence instead of a crash, and what lets the other tests run with no Gemini or OpenAI call.

**Under test.** `tests/backend/be_test.py` against `SimplifyRequest`, `SimplificationService`, `map_exception`, `MockLLMProvider`, and `POST /simplify` through `TestClient`.

**Left unchanged.** `src/backend`, the extension, Nginx, Docker, and `.env`.

**Setup.** Repository root. `tests/backend/conftest.py` adds `src/backend` to the import path. `get_llm_provider.cache_clear()` runs before each test. No Gemini or OpenAI call.

**Steps.**

```text
python -m pytest tests/backend/be_test.py --cov=api --cov=services --cov=contracts --cov=llm --cov-report=term-missing
```

**Pass rule.** The status and body match the oracle in the table. A pass means this run matched that oracle.

## Result

Run on 22 October 2026. 16 passed.

| Test ID | Technique | Requirement or coverage target | Prefix/setup | Test input/action | Expected result/oracle | Actual result | Pass/Fail | Interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BE-01 | Smoke | `GET /health`, `GET /` | TestClient, no keys | GET both paths | 200, `{"status":"ok","mode":"stateless"}` | Both paths returned 200 and that JSON | Pass | Matched the oracle |
| BE-02 | Valid class | `SimplifyRequest` defaults | Fresh model | `text` of one character; omit `level` and `provider` | Accepts `level` 2 and `provider` `gemini` | `level` 2, `provider` `gemini` | Pass | Matched the oracle |
| BE-03 | Boundary | `level` in range | Other fields valid | `level` 1 and `level` 3 | Both accepted | Both accepted | Pass | Matched the oracle |
| BE-04 | Boundary | `level` outside range | Other fields valid | `level` 0 and `level` 4 | 422 | 422 for both | Pass | Matched the oracle |
| BE-05 | Invalid class | `text` minimum length after strip | `str_strip_whitespace` on | `text` `""` and `text` `"   "` | 422 | 422 for both | Pass | Matched the oracle |
| BE-06 | Invalid class | `extra="forbid"` | | `{"text":"<p>a</p>","note":"x"}` | 422 | 422 | Pass | Matched the oracle |
| BE-07 | Equivalence class | Unknown provider name | Cache cleared | `POST /simplify` with `provider` `claude` | 400 from `TransformationError` | 400, detail `Unsupported LLM provider requested: claude` | Pass | Matched the oracle |
| BE-08 | Metamorphic | `MockLLMProvider.simplify` | | Same HTML at levels 1, 2, and 3 | Each output equals the input | Each output was `<p>a</p>` | Pass | Matched the oracle |
| BE-09 | Test double | Empty-output guard | Fake provider | Return `""`, then `None` | 503, `Model response violated schema guardrails.` | 503 and that detail for both | Pass | Matched the oracle |
| BE-10 | Branch the route cannot take | Empty-text guard | `SimplifyRequest.model_construct(text="")` | Call `simplify` directly | 400, `No HTML provided for simplification.` | 400 and that detail | Pass | Matched the oracle |
| BE-11 | Branch | `map_exception` passthrough | | `TransformationError(400, "No HTML provided for simplification.")` | Same status and same detail | 400 and that detail | Pass | Matched the oracle |
| BE-12 | Boundary of the classifier | Timeout branch | | `TimeoutError`, and `Exception("timed out")` | 504, `The transformation provider timed out.` | 504 and that detail for both | Pass | Matched the oracle |
| BE-13 | Equivalence class | Connection branch | | Class name `APIConnectionError`, or a message containing `unreachable` | 503, `The transformation provider could not be reached.` | 503 and that detail for both | Pass | Matched the oracle |
| BE-14 | Equivalence class | Missing API key | | `RuntimeError("OPENAI_API_KEY is not set in environment variables.")` | 500, `An unexpected error occurred while reshaping the text.` | 500 and that detail | Pass | Matched the oracle |
| BE-15 | Data-flow | Route plus mock | TestClient | `provider` `mock` and a short HTML `text` | 200, `simplified` equals `text`, no `detail` | 200, `{"simplified":"<p>a</p>"}` | Pass | Matched the oracle |
| BE-16 | Equivalence class | Gemini `APIError` | `google.genai` imported | `map_exception` on an `APIError` instance | 503, `The transformation provider returned an unusable response.` | 503 and that detail | Pass | Matched the oracle |

Every listed input did what the oracle said. One character of text is accepted, and a missing `level` and `provider` become 2 and `gemini`. Levels 1 and 3 are accepted. Level 0, level 4, `""`, `"   "`, and an extra JSON field are 422. `provider: "claude"` is 400 with `Unsupported LLM provider requested: claude`. The mock returns `<p>a</p>` unchanged at levels 1, 2, and 3, including through `POST /simplify`, and the body has no `detail`. An empty model string and `None` are 503, `Model response violated schema guardrails.` An empty string built past validation is 400, `No HTML provided for simplification.` A `TransformationError` keeps its own status and detail. `TimeoutError` and a message `timed out` are 504. A class named `APIConnectionError` and a message containing `unreachable` are 503. A missing OpenAI key is 500, `An unexpected error occurred while reshaping the text.` A Gemini `APIError` is 503, `The transformation provider returned an unusable response.`

## Coverage

| Target | Statements | Missed | Cover |
| --- | ---: | ---: | ---: |
| `api/errors.py` (`map_exception`) | 38 | 2 (lines 35–36, the import-failure branch) | 95% |
| `services/simplification_service.py` | 12 | 0 | 100% |
| `api/routes/simplify.py` (`POST /simplify`) | 18 | 0 | 100% |

`POST /simplify` and `SimplificationService.simplify` ran every statement. `map_exception` ran every branch this suite can reach. Lines 35–36 of `api/errors.py` run only when `google.genai` cannot be imported, and that package did import. `llm/gemini.py` and `llm/openai.py` stayed partly uncovered because those clients were not called.
