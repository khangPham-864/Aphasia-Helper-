# Integration tests

## Protocol

**Purpose.** This suite checks the join. The fields `background.js` sends are the fields the API accepts, and `simplified` is the field it reads back. The port, body limit, and timeout in nginx, Compose, and the Dockerfile match that request. The mock provider stands in for the model. No live model call. INT-07 is the only row that watches a real page in the browser.

**Under test.** INT-01 through INT-05 use `tests/integration/test_simplify_response.py` and `TestClient`. INT-08 and INT-09 belong in `test_extension_backend.py`. INT-10 belongs in `test_deployment_config.py`. Panel sentences for INT-05 are the same sentences as FE-01 and FE-02.

**Files.**

| File | IDs |
| --- | --- |
| `test_simplify_response.py` | INT-01, INT-02, INT-03, INT-04, INT-05 |
| `test_extension_backend.py` | INT-08, INT-09 |
| `test_deployment_config.py` | INT-10 |
| This note only | INT-06, INT-07 |

**Left unchanged.** The extension, `src/backend`, Nginx, Docker, and `.env`. No Chrome. No live model call.

**Setup.** Repository root. `tests/integration/conftest.py` adds `src/backend` to the import path. `get_llm_provider.cache_clear()` runs before each test. INT-04 clears the Gemini key inside that test only.

**Steps.**

```text
python -m pytest tests/integration
```

The log is `tests/integration/test-run.txt`. INT-07 is the manual hop in the root README: load the extension, open Australia Post, click **Make easy**, and look at the page.

**Pass rule.** The HTTP status, JSON, and the settings files match the oracle. INT-06 is a selection rule and has no run until those files change. INT-07 passes only when the side panel shows `DONE!` and the page body changes.

## Result

Run on 22 October 2026. INT-01 through INT-05, INT-08, INT-09, and INT-10 passed. INT-06 and INT-07 were not run.

| Test ID | File | Technique | Requirement or coverage target | Prefix/setup | Test input/action | Expected result/oracle | Actual result | Pass/Fail | Interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INT-01 | `test_simplify_response.py` | Smoke | App starts | TestClient | `GET /health` | 200 and `status` `ok`, before any simplify call | 200, `status` `ok` | Pass | Matched the oracle |
| INT-02 | `test_simplify_response.py` | Contract, data-flow | Body `background.js` accepts | | `POST /simplify` with `text`, `level` 2, `provider` `mock` | 200, only `simplified`, and that string equals `text` | 200, `{"simplified":"&lt;p&gt;a&lt;/p&gt;"}` | Pass | Matched the oracle |
| INT-03 | `test_simplify_response.py` | Metamorphic | Mock ignores `level` on the HTTP boundary | Same `text` | `provider` `mock`, levels 1 and 3 | Both bodies equal the input | Both bodies were `{"simplified":"&lt;p&gt;a&lt;/p&gt;"}` | Pass | Matched the oracle |
| INT-04 | `test_simplify_response.py` | Contract | Omitted `provider` selects Gemini | Gemini key cleared inside this test only | `POST /simplify` with `text` and `level` only | 500 and the generic 500 `detail`. The panel sentence for 500 is `Cannot make words easier. Try later.` | 500, that detail, that sentence | Pass | Matched the oracle |
| INT-05 | `test_simplify_response.py` | Pair of sides | Status codes the extension copies | 422 and 400 from the app. 503, 504, and 500 from `map_exception` | 422, 400, 503, 504, 500 | Each code maps to `Cannot make words easier. Try later.` A 200 body with no `simplified` string becomes status 500. Status 502 maps to `Cannot connect. Try later.` | Those sentences. Empty 200 body became status 500. `TestClient` did not produce 502 | Pass | Matched the oracle |
| INT-06 | This note only | Change impact | Selection rule | | Edit `simplified` or `provider` | Rerun INT-02 and FE-01. Edit `BLOCKED_SITES` and rerun FE-04 through FE-06 only | No edit was made, so this row was not run | Not run | Selection rule only |
| INT-07 | This note only | Manual smoke | Real extension hop | Docker or local Uvicorn on port 8080, extension loaded | Root README checklist on Australia Post | The side panel reaches `DONE!` and the page body changes | Not run in this session | Not run | Needs the browser |
| INT-08 | `test_extension_backend.py` | Contract | Fields on both sides | Read `background.js` and the request model | Compare the keys sent with the keys accepted, and the key read with the key returned | The keys sent are the keys accepted. The key read is `simplified` | `background.js` sends `text`, `level`, and `provider`. Those are the request fields. The response field is `simplified`. A mock POST returned only that key | Pass | Matched the oracle |
| INT-09 | `test_extension_backend.py` | Boundary | Large body and stateless calls | Mock provider over HTTP | A 250,000-character body, then two calls in a row | The large body comes back whole. The second call does not depend on the first | The 250,000-character body came back whole. The next body was `&lt;p&gt;b&lt;/p&gt;` | Pass | Matched the oracle |
| INT-10 | `test_deployment_config.py` | Contract | Ports, body limit, timeout | Read `background.js`, `manifest.json`, `docker-compose.yaml`, `deployment/nginx.conf`, `Dockerfile`, and `.gitignore` | Compare the settings | The extension URL is allowed by the manifest and is the Compose gateway port. Nginx forwards to the Dockerfile port. The health check hits `/health`. The body limit covers 250,000 characters. The nginx read timeout is longer than the model timeout. `.env` is listed in `.gitignore` | The URL is `http://localhost:8080/simplify`, the manifest allows that origin, and Compose publishes `8080:80`. Nginx proxies to `backend:8000`, and the Dockerfile exposes `8000`. The health check calls `/health` on port 8000. The body limit is 16m. The nginx read timeout is 300s and the Gemini timeout is 240s. `.env` is its own line in `.gitignore` | Pass | Matched the oracle |

`GET /health` returned 200 and `status` `ok` before any simplify call. `POST /simplify` with `provider` `mock` returned only `{"simplified":"<p>a</p>"}` at levels 1, 2, and 3. The same mock call with a 250,000-character body returned that body whole, and the next call returned `<p>b</p>` rather than the first body. `background.js` sends `text`, `level`, and `provider`. Those are the fields `SimplifyRequest` accepts, and the field the extension reads is `simplified`. Omitting `provider`, with the Gemini key cleared inside that test, returned 500 and `An unexpected error occurred while reshaping the text.` The panel sentence for that 500 is `Cannot make words easier. Try later.` Statuses 422, 400, 503, 504, and 500 use that same sentence. A 200 body with no `simplified` string is status 500. Status 502 uses `Cannot connect. Try later.` `TestClient` did not produce a 502. The extension URL `http://localhost:8080/simplify` is allowed by the manifest and is the Compose gateway port `8080`. Nginx forwards to `backend:8000`, which is the Dockerfile port. The Compose health check requests `/health` on that port. `client_max_body_size` is 16m, which covers 250,000 characters. `proxy_read_timeout` is 300s, which is longer than the Gemini client timeout of 240s. `.env` is listed on its own line in `.gitignore`. INT-06 was not run because no file in that rule was edited. INT-07 was not run because the browser was not opened on Australia Post.
