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
python -m pytest tests/backend --cov=api --cov=services --cov=contracts --cov=llm --cov=prompts --cov-config=tests/backend/.coveragerc --cov-report=term-missing --cov-report=html:tests/backend/coverage-html
```

The text report is `tests/backend/coverage-report.txt`. The HTML report is `tests/backend/coverage-html/index.html`.

**Pass rule.** The status, body, and prompt text match the oracle in the table. A pass means this run matched that oracle.

## Result

Run on 22 October 2026. 35 passed.

| Test ID | File | Technique | Requirement or coverage target | Prefix/setup | Test input/action | Expected result/oracle | Actual result | Pass/Fail | Interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BE-01 | `test_api.py` | Smoke | `GET /health`, `GET /` | TestClient, no keys | GET both paths | 200, `{"status":"ok","mode":"stateless"}` | Both paths returned 200 and that JSON | Pass | Matched the oracle |
| BE-02 | `test_contracts.py` | Valid class | `SimplifyRequest` defaults | Fresh model | `text` of one character; omit `level` and `provider` | Accepts `level` 2 and `provider` `gemini` | `level` 2, `provider` `gemini` | Pass | Matched the oracle |
| BE-03 | `test_contracts.py` | Boundary | `level` in range | Other fields valid | `level` 1 and `level` 3 | Both accepted | Both accepted | Pass | Matched the oracle |
| BE-04 | `test_contracts.py` | Boundary | `level` outside range | Other fields valid | `level` 0 and `level` 4 | 422 | 422 for both | Pass | Matched the oracle |
| BE-05 | `test_contracts.py` | Invalid class | `text` minimum length after strip | `str_strip_whitespace` on | `text` `""` and `text` `"   "` | 422 | 422 for both | Pass | Matched the oracle |
| BE-06 | `test_contracts.py` | Invalid class | `extra="forbid"` | | `{"text":"&lt;p&gt;a&lt;/p&gt;","note":"x"}` | 422 | 422 | Pass | Matched the oracle |
| BE-07 | `test_api.py` | Equivalence class | Unknown provider name | Cache cleared | `POST /simplify` with `provider` `claude` | 400 from `TransformationError` | 400, detail `Unsupported LLM provider requested: claude` | Pass | Matched the oracle |
| BE-08 | `test_providers.py` | Metamorphic | `MockLLMProvider.simplify` | | Same HTML at levels 1, 2, and 3 | Each output equals the input | Each output was `&lt;p&gt;a&lt;/p&gt;` | Pass | Matched the oracle |
| BE-09 | `test_service.py` | Test double | Empty-output guard | Fake provider | Return `""`, then `None` | 503, `Model response violated schema guardrails.` | 503 and that detail for both | Pass | Matched the oracle |
| BE-10 | `test_service.py` | Branch the route cannot take | Empty-text guard | `SimplifyRequest.model_construct(text="")` | Call `simplify` directly | 400, `No HTML provided for simplification.` | 400 and that detail | Pass | Matched the oracle |
| BE-11 | `test_errors.py` | Branch | `map_exception` passthrough | | `TransformationError(400, "No HTML provided for simplification.")` | Same status and same detail | 400 and that detail | Pass | Matched the oracle |
| BE-12 | `test_errors.py` | Boundary of the classifier | Timeout branch | | `TimeoutError`, and `Exception("timed out")` | 504, `The transformation provider timed out.` | 504 and that detail for both | Pass | Matched the oracle |
| BE-13 | `test_errors.py` | Equivalence class | Connection branch | | Class name `APIConnectionError`, or a message containing `unreachable` | 503, `The transformation provider could not be reached.` | 503 and that detail for both | Pass | Matched the oracle |
| BE-14 | `test_errors.py` | Equivalence class | Missing API key | | `RuntimeError("OPENAI_API_KEY is not set in environment variables.")` | 500, `An unexpected error occurred while reshaping the text.` | 500 and that detail | Pass | Matched the oracle |
| BE-15 | `test_api.py` | Data-flow | Route plus mock | TestClient | `provider` `mock` and a short HTML `text` | 200, `simplified` equals `text`, no `detail` | 200, `{"simplified":"&lt;p&gt;a&lt;/p&gt;"}` | Pass | Matched the oracle |
| BE-16 | `test_errors.py` | Equivalence class | Gemini `APIError` | `google.genai` imported | `map_exception` on an `APIError` instance | 503, `The transformation provider returned an unusable response.` | 503 and that detail | Pass | Matched the oracle |
| BE-17 | `test_contracts.py` | Valid class | Whitespace strip | | `text` `"  &lt;p&gt;x&lt;/p&gt;  "` | Stored text is `&lt;p&gt;x&lt;/p&gt;` | Stored text was `&lt;p&gt;x&lt;/p&gt;` | Pass | Matched the oracle |
| BE-18 | `test_contracts.py` | Invalid class | Response `extra="forbid"` | | `SimplifyResponse` with an extra field | Rejected | `ValidationError` | Pass | Matched the oracle |
| BE-19 | `test_contracts.py` | Boundary | `level` below zero | | `level` `-1` | Rejected | `ValidationError` | Pass | Matched the oracle |
| BE-20 | `test_service.py` | Data-flow | Provider output | Fake provider | Input `&lt;p&gt;hard&lt;/p&gt;`. The provider returns `&lt;p&gt;easy&lt;/p&gt;` | `simplified` is `&lt;p&gt;easy&lt;/p&gt;` | `simplified` was `&lt;p&gt;easy&lt;/p&gt;` | Pass | Matched the oracle |
| BE-21 | `test_service.py` | Data-flow | Arguments passed to the provider | Level 3 | Call `simplify` with that HTML | The provider is called with that HTML and level 3 | Called with (`&lt;p&gt;a&lt;/p&gt;`, 3) | Pass | Matched the oracle |
| BE-22 | `test_service.py` | Branch | Empty text does not call the provider | `model_construct(text="")` | Call `simplify` directly | 400, and the provider call list is empty | 400, and the call list was empty | Pass | Matched the oracle |
| BE-23 | `test_errors.py` | Branch | `require` | | Call `require(True, 418, "custom message")`, then `require(False, 418, "custom message")` | The true call raises nothing. The false call raises 418 with `custom message` | The true call did not raise. The false call was 418 with `custom message` | Pass | Matched the oracle |
| BE-24 | `test_errors.py` | Equivalence class | 500 detail | | `ValueError("secret-key-123 internal path")` | 500, and `detail` does not contain `secret-key-123` | 500, and `secret-key-123` was absent | Pass | Matched the oracle |
| BE-25 | `test_api.py` | Invalid class | 422 does not call the provider | Fake provider on the route | `""`, `"   "`, level 0, level 4, an extra field, and `{}` | 422, and the provider call list is empty | 422 for all six bodies, and the call list was empty | Pass | Matched the oracle |
| BE-26 | `test_api.py` | Data-flow | Level on the route | Fake provider | `POST /simplify` with level 1 | 200, and the provider was called with that HTML and level 1 | 200, called with (`&lt;p&gt;a&lt;/p&gt;`, 1) | Pass | Matched the oracle |
| BE-27 | `test_api.py` | Equivalence class | Provider failures on the route | Fake provider raises, then returns `""` | `POST /simplify` four times | `TimeoutError` is 504. `ConnectionError("connection failed")` is 503. `RuntimeError` is 500. `""` is 503, not 200 | 504, 503, 500, and 503 with those details | Pass | Matched the oracle |
| BE-28 | `test_api.py` | Equivalence class | Missing Gemini key on the route | Key cleared inside the test | `provider` `gemini` | 500, and `detail` does not contain `GEMINI_API_KEY` | 500, and `GEMINI_API_KEY` was absent | Pass | Matched the oracle |
| BE-29 | `test_api.py` | Contract | CORS | `Origin: chrome-extension://abc` | OPTIONS `/simplify` preflight | 200, `access-control-allow-origin` is `*`, and credentials are not allowed | 200, allow-origin `*`, credentials header was not `true` | Pass | Matched the oracle |
| BE-30 | `test_providers.py` | Equivalence class | Factory names | `LLM_PROVIDER` set to `mock` inside the test | `"mock"`, `"  MOCK "`, and `""` | All three return `MockLLMProvider`. `""` uses `LLM_PROVIDER` | All three were `MockLLMProvider` | Pass | Matched the oracle |
| BE-31 | `test_providers.py` | Equivalence class | Missing key at construction | Keys cleared inside the test | `gemini`, `openai`, and `gpt` | `RuntimeError` whose message names that key | `GEMINI_API_KEY` for gemini. `OPENAI_API_KEY` for openai and gpt | Pass | Matched the oracle |
| BE-32 | `test_providers.py` | Equivalence class | Code-fence strip | Gemini and OpenAI strippers | An html fence, a plain fence, surrounding spaces, and a bare `&lt;p&gt;` | The fence and the spaces are removed. The bare `&lt;p&gt;` stays | Both strippers returned `&lt;p&gt;a&lt;/p&gt;` for the fences and left the bare `&lt;p&gt;` | Pass | Matched the oracle |
| BE-33 | `test_providers.py` | Data-flow | Gemini prompt | Fake GenAI client | Levels 1, 2, and 3 | The prompt contains `RULES_BY_LEVEL[level]` and the page HTML. The fence is stripped. A `None` reply becomes `""` | Each prompt matched that level’s template. The fence became `&lt;p&gt;z&lt;/p&gt;`. A `None` reply became `""` | Pass | Matched the oracle |
| BE-34 | `test_providers.py` | Data-flow | OpenAI prompt | Fake chat client | Level 1 | The message contains level 1’s rules. The returned HTML is the text inside the fence | The message contained the level 1 rules and the page HTML. The output was `&lt;p&gt;z&lt;/p&gt;` | Pass | Matched the oracle |
| BE-35 | `test_prompts.py` | Equivalence class | Prompt wiring | | `RULES_BY_LEVEL` and `HTML_USER_PROMPT_TEMPLATE` | Keys are exactly 1, 2, and 3. The three rule texts differ. Each contains `SHARED_RULES`. The template has slots for the rules and the page | Keys were 1, 2, and 3. The three texts differed. Each contained `SHARED_RULES`. The template had `{rules}` and `{content}` | Pass | Matched the oracle |

One character of text is accepted, and a missing `level` and `provider` become 2 and `gemini`. `"  <p>x</p>  "` is stored as `<p>x</p>`. Levels 1 and 3 are accepted. Level -1 is rejected by the model. Level 0, level 4, `""`, `"   "`, and an extra JSON field are 422, and none of those requests called the provider. An extra field on `SimplifyResponse` is rejected. `provider: "claude"` is 400 with `Unsupported LLM provider requested: claude`. The mock returns `<p>a</p>` unchanged at levels 1, 2, and 3, including through `POST /simplify`, and the body has no `detail`. `"mock"`, `"  MOCK "`, and `""` (with `LLM_PROVIDER` set to `mock` inside that test) all returned `MockLLMProvider`. A provider reply of `<p>easy</p>` for input `<p>hard</p>` is what `simplified` contains. The service and the route both pass the HTML and the chosen level to the provider. An empty model string and `None` are 503, `Model response violated schema guardrails.`, including when the empty string comes back through the route. An empty string built past validation is 400, `No HTML provided for simplification.`, and the provider call list stays empty. A `TransformationError` keeps its own status and detail. `require(True, 418, "custom message")` does not raise. `require(False, 418, "custom message")` raises 418 with that detail. `TimeoutError` and a message `timed out` are 504, on `map_exception` and on the route. A class named `APIConnectionError`, a message containing `unreachable`, and `ConnectionError("connection failed")` on the route are 503. A missing OpenAI key, a `ValueError("secret-key-123 internal path")`, and a `RuntimeError` on the route are 500, `An unexpected error occurred while reshaping the text.` That 500 detail does not contain `secret-key-123`. A missing Gemini key on the route is the same 500, and the detail does not contain `GEMINI_API_KEY`. Constructing `gemini` with no key raises `RuntimeError` naming `GEMINI_API_KEY`. Constructing `openai` or `gpt` with no key raises `RuntimeError` naming `OPENAI_API_KEY`. A Gemini `APIError` is 503, `The transformation provider returned an unusable response.` Both fence strippers turn an html fence, a plain fence, and a fence with surrounding spaces into `<p>a</p>`, and they leave a bare `<p>` unchanged. The fake Gemini client received the level’s rules plus the page HTML for levels 1, 2, and 3, the fence was removed, and a `None` reply became `""`. The fake OpenAI client received level 1’s rules and returned the HTML inside the fence. `RULES_BY_LEVEL` is exactly keys 1, 2, and 3, the three texts differ, each contains `SHARED_RULES`, and the template has `{rules}` and `{content}`. A chrome-extension preflight returned 200, `access-control-allow-origin` was `*`, and credentials were not allowed. No live Gemini or OpenAI call was made.

## Coverage

This table is the 22 October 2026 run of BE-01 through BE-35. The same numbers are in `tests/backend/coverage-report.txt`.

| Target | Statements | Missed | Cover |
| --- | ---: | ---: | ---: |
| `api/errors.py` | 38 | 2 (lines 35–36, the import-failure branch) | 95% |
| `api/routes/health.py` | 8 | 0 | 100% |
| `api/routes/simplify.py` | 18 | 0 | 100% |
| `contracts/simplification.py` | 9 | 0 | 100% |
| `llm/__init__.py` | 17 | 0 | 100% |
| `llm/base.py` | 2 | 0 | 100% |
| `llm/gemini.py` | 19 | 0 | 100% |
| `llm/mock.py` | 3 | 0 | 100% |
| `llm/openai.py` | 17 | 0 | 100% |
| `prompts.py` | 13 | 0 | 100% |
| `services/simplification_service.py` | 12 | 0 | 100% |
| Total | 156 | 2 | 99% |

`POST /simplify`, `SimplificationService.simplify`, the request and response models, the provider factory, both wrappers, and `prompts.py` ran every statement. The Gemini and OpenAI clients in that run were fakes. `map_exception` missed lines 35–36 of `api/errors.py`, which run only when `google.genai` cannot be imported, and that package did import.
