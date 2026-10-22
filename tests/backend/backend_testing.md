# Backend tests

## Protocol

**Purpose.** This suite checks the code around the model. A bad request never reaches a provider. A provider failure becomes one HTTP status, and the `detail` string does not contain the key or the exception text. The mock returns the input HTML. Each level’s prompt is that level’s rules plus the page HTML. No live Gemini or OpenAI call.

**Under test.** `SimplifyRequest`, `SimplifyResponse`, `SimplificationService`, `map_exception`, the provider factory, `MockLLMProvider`, the Gemini and OpenAI wrappers with fake clients, `prompts.py`, and `POST /simplify` through `TestClient`.

**Files.**

| File | IDs |
| --- | --- |
| `test_api.py` | BE-01, BE-07, BE-15, BE-25, BE-26, BE-27, BE-28, BE-29 |
| `test_contracts.py` | BE-02, BE-03, BE-04, BE-05, BE-06, BE-17, BE-18, BE-19 |
| `test_providers.py` | BE-08, BE-30, BE-31, BE-32, BE-33, BE-34 |
| `test_service.py` | BE-09, BE-10, BE-20, BE-21, BE-22 |
| `test_errors.py` | BE-11, BE-12, BE-13, BE-14, BE-16, BE-23, BE-24 |
| `test_prompts.py` | BE-35 |

**Left unchanged.** `src/backend`, the extension, Nginx, Docker, and `.env`.

**Setup.** Repository root. `tests/backend/conftest.py` adds `src/backend` to the import path. `get_llm_provider.cache_clear()` runs before each test. Gemini and OpenAI clients are fakes. No live model call.

**Steps.**

```text
python -m pytest tests/backend --cov=api --cov=services --cov=contracts --cov=llm --cov-report=term-missing
```

**Pass rule.** The status, body, and prompt text match the oracle in the table. A pass means this run matched that oracle.

## Result

Run on 22 October 2026. BE-01 through BE-16 passed. BE-17 through BE-35 are not run.

| Test ID | File | Technique | Requirement or coverage target | Prefix/setup | Test input/action | Expected result/oracle | Actual result | Pass/Fail | Interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BE-01 | `test_api.py` | Smoke | `GET /health`, `GET /` | TestClient, no keys | GET both paths | 200, `{"status":"ok","mode":"stateless"}` | Both paths returned 200 and that JSON | Pass | Matched the oracle |
| BE-02 | `test_contracts.py` | Valid class | `SimplifyRequest` defaults | Fresh model | `text` of one character; omit `level` and `provider` | Accepts `level` 2 and `provider` `gemini` | `level` 2, `provider` `gemini` | Pass | Matched the oracle |
| BE-03 | `test_contracts.py` | Boundary | `level` in range | Other fields valid | `level` 1 and `level` 3 | Both accepted | Both accepted | Pass | Matched the oracle |
| BE-04 | `test_contracts.py` | Boundary | `level` outside range | Other fields valid | `level` 0 and `level` 4 | 422 | 422 for both | Pass | Matched the oracle |
| BE-05 | `test_contracts.py` | Invalid class | `text` minimum length after strip | `str_strip_whitespace` on | `text` `""` and `text` `"   "` | 422 | 422 for both | Pass | Matched the oracle |
| BE-06 | `test_contracts.py` | Invalid class | `extra="forbid"` | | `{"text":"<p>a</p>","note":"x"}` | 422 | 422 | Pass | Matched the oracle |
| BE-07 | `test_api.py` | Equivalence class | Unknown provider name | Cache cleared | `POST /simplify` with `provider` `claude` | 400 from `TransformationError` | 400, detail `Unsupported LLM provider requested: claude` | Pass | Matched the oracle |
| BE-08 | `test_providers.py` | Metamorphic | `MockLLMProvider.simplify` | | Same HTML at levels 1, 2, and 3 | Each output equals the input | Each output was `<p>a</p>` | Pass | Matched the oracle |
| BE-09 | `test_service.py` | Test double | Empty-output guard | Fake provider | Return `""`, then `None` | 503, `Model response violated schema guardrails.` | 503 and that detail for both | Pass | Matched the oracle |
| BE-10 | `test_service.py` | Branch the route cannot take | Empty-text guard | `SimplifyRequest.model_construct(text="")` | Call `simplify` directly | 400, `No HTML provided for simplification.` | 400 and that detail | Pass | Matched the oracle |
| BE-11 | `test_errors.py` | Branch | `map_exception` passthrough | | `TransformationError(400, "No HTML provided for simplification.")` | Same status and same detail | 400 and that detail | Pass | Matched the oracle |
| BE-12 | `test_errors.py` | Boundary of the classifier | Timeout branch | | `TimeoutError`, and `Exception("timed out")` | 504, `The transformation provider timed out.` | 504 and that detail for both | Pass | Matched the oracle |
| BE-13 | `test_errors.py` | Equivalence class | Connection branch | | Class name `APIConnectionError`, or a message containing `unreachable` | 503, `The transformation provider could not be reached.` | 503 and that detail for both | Pass | Matched the oracle |
| BE-14 | `test_errors.py` | Equivalence class | Missing API key | | `RuntimeError("OPENAI_API_KEY is not set in environment variables.")` | 500, `An unexpected error occurred while reshaping the text.` | 500 and that detail | Pass | Matched the oracle |
| BE-15 | `test_api.py` | Data-flow | Route plus mock | TestClient | `provider` `mock` and a short HTML `text` | 200, `simplified` equals `text`, no `detail` | 200, `{"simplified":"<p>a</p>"}` | Pass | Matched the oracle |
| BE-16 | `test_errors.py` | Equivalence class | Gemini `APIError` | `google.genai` imported | `map_exception` on an `APIError` instance | 503, `The transformation provider returned an unusable response.` | 503 and that detail | Pass | Matched the oracle |
| BE-17 | `test_contracts.py` | Valid class | Whitespace strip | | `text` `"  <p>x</p>  "` | Stored text is `<p>x</p>` | | Not run | |
| BE-18 | `test_contracts.py` | Invalid class | Response `extra="forbid"` | | `SimplifyResponse` with an extra field | Rejected | | Not run | |
| BE-19 | `test_contracts.py` | Boundary | `level` below zero | | `level` `-1` | Rejected | | Not run | |
| BE-20 | `test_service.py` | Data-flow | Provider output | Fake provider returns `<p>easy</p>` for input `<p>hard</p>` | `simplified` is `<p>easy</p>` | | Not run | |
| BE-21 | `test_service.py` | Data-flow | Arguments passed to the provider | Level 3 | The provider is called with that HTML and level 3 | | Not run | |
| BE-22 | `test_service.py` | Branch | Empty text does not call the provider | `model_construct(text="")` | 400, and the provider call list is empty | | Not run | |
| BE-23 | `test_errors.py` | Branch | `require` | | `require(True)` raises nothing. `require(False, 418, "custom message")` raises 418 with that detail | | Not run | |
| BE-24 | `test_errors.py` | Equivalence class | 500 detail | | `ValueError("secret-key-123 internal path")` | 500, and `detail` does not contain `secret-key-123` | | Not run | |
| BE-25 | `test_api.py` | Invalid class | 422 does not call the provider | Fake provider on the route | `""`, `"   "`, level 0, level 4, an extra field, and `{}` | 422, and the provider call list is empty | | Not run | |
| BE-26 | `test_api.py` | Data-flow | Level on the route | Fake provider | `POST /simplify` with level 1 | 200, and the provider was called with that HTML and level 1 | | Not run | |
| BE-27 | `test_api.py` | Equivalence class | Provider failures on the route | Fake provider raises, then returns `""` | `TimeoutError` is 504. `ConnectionError` is 503. `RuntimeError` is 500. `""` is 503, not 200 | | Not run | |
| BE-28 | `test_api.py` | Equivalence class | Missing Gemini key on the route | Key cleared inside the test | `provider` `gemini` | 500, and `detail` does not contain `GEMINI_API_KEY` | | Not run | |
| BE-29 | `test_api.py` | Contract | CORS | `Origin: chrome-extension://abc` | Preflight is 200, `access-control-allow-origin` is `*`, and credentials are not allowed | | Not run | |
| BE-30 | `test_providers.py` | Equivalence class | Factory names | | `"mock"`, `"  MOCK "`, and `""` | All three return `MockLLMProvider`. `""` uses `LLM_PROVIDER` | | Not run | |
| BE-31 | `test_providers.py` | Equivalence class | Missing key at construction | Keys cleared inside the test | `gemini`, `openai`, and `gpt` | `RuntimeError` whose message names that key | | Not run | |
| BE-32 | `test_providers.py` | Equivalence class | Code-fence strip | Gemini and OpenAI strippers | A ` ```html ` fence, a plain fence, surrounding spaces, and a bare `<p>` | The fence and the spaces are removed. The bare `<p>` stays | | Not run | |
| BE-33 | `test_providers.py` | Data-flow | Gemini prompt | Fake GenAI client | Levels 1, 2, and 3 | The prompt contains `RULES_BY_LEVEL[level]` and the page HTML. The fence is stripped. A `None` reply becomes `""` | | Not run | |
| BE-34 | `test_providers.py` | Data-flow | OpenAI prompt | Fake chat client | Level 1 | The message contains level 1’s rules. The returned HTML is the text inside the fence | | Not run | |
| BE-35 | `test_prompts.py` | Equivalence class | Prompt wiring | | `RULES_BY_LEVEL` and `HTML_USER_PROMPT_TEMPLATE` | Keys are exactly 1, 2, and 3. The three rule texts differ. Each contains `SHARED_RULES`. The template has slots for the rules and the page | | Not run | |

BE-01 through BE-16 did what the oracle said. One character of text is accepted, and a missing `level` and `provider` become 2 and `gemini`. Levels 1 and 3 are accepted. Level 0, level 4, `""`, `"   "`, and an extra JSON field are 422. `provider: "claude"` is 400 with `Unsupported LLM provider requested: claude`. The mock returns `<p>a</p>` unchanged at levels 1, 2, and 3, including through `POST /simplify`, and the body has no `detail`. An empty model string and `None` are 503, `Model response violated schema guardrails.` An empty string built past validation is 400, `No HTML provided for simplification.` A `TransformationError` keeps its own status and detail. `TimeoutError` and a message `timed out` are 504. A class named `APIConnectionError` and a message containing `unreachable` are 503. A missing OpenAI key is 500, `An unexpected error occurred while reshaping the text.` A Gemini `APIError` is 503, `The transformation provider returned an unusable response.` BE-17 through BE-35 are recorded and have not been run, so this note does not claim those results.

## Coverage

This table is the 22 October run of BE-01 through BE-16.

| Target | Statements | Missed | Cover |
| --- | ---: | ---: | ---: |
| `api/errors.py` (`map_exception`) | 38 | 2 (lines 35–36, the import-failure branch) | 95% |
| `services/simplification_service.py` | 12 | 0 | 100% |
| `api/routes/simplify.py` (`POST /simplify`) | 18 | 0 | 100% |

`POST /simplify` and `SimplificationService.simplify` ran every statement in that run. `map_exception` ran every branch that run could reach. Lines 35–36 of `api/errors.py` run only when `google.genai` cannot be imported, and that package did import. `llm/gemini.py` and `llm/openai.py` stayed partly uncovered because those clients were not called. BE-32, BE-33, and BE-34 are the rows that would exercise those clients with fakes.
