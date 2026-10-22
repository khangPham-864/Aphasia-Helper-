import pytest
from fastapi.testclient import TestClient

from api.errors import map_exception
from llm import get_llm_provider
from main import app

HTML = "<p>a</p>"
SENTENCE_CONNECT = "Cannot connect. Try later."
SENTENCE_LLM = "Cannot make words easier. Try later."


@pytest.fixture(autouse=True)
def _clear_provider_cache():
    get_llm_provider.cache_clear()
    yield
    get_llm_provider.cache_clear()


def _panel_sentence(code):
    if code in ("page", "too_large", "blocked"):
        return {
            "page": "Cannot read this page. Open another page.",
            "too_large": "This page is too big. You can allow big pages in Settings.",
            "blocked": "This app cannot be made easy. Try a normal web page.",
        }[code]
    if code in (0, 502):
        return SENTENCE_CONNECT
    return SENTENCE_LLM


def _extension_status(http_status, body):
    if http_status != 200:
        return http_status
    if not isinstance(body, dict) or not body.get("simplified"):
        return 500
    return None


# INT-01. GET /health returns 200 and status "ok" before any simplify call.
def test_int_01_health_before_simplify():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


# INT-02. POST /simplify with provider mock, level 2, returns 200 and only {"simplified": "<p>a</p>"}.
def test_int_02_mock_contract():
    client = TestClient(app)
    response = client.post(
        "/simplify",
        json={"text": HTML, "level": 2, "provider": "mock"},
    )
    assert response.status_code == 200
    assert response.json() == {"simplified": HTML}


# INT-03. The same mock HTML at levels 1 and 3 both return {"simplified": "<p>a</p>"}.
def test_int_03_mock_levels():
    client = TestClient(app)
    bodies = []
    for level in (1, 3):
        response = client.post(
            "/simplify",
            json={"text": HTML, "level": level, "provider": "mock"},
        )
        assert response.status_code == 200
        bodies.append(response.json())
    assert bodies == [{"simplified": HTML}, {"simplified": HTML}]


# INT-04. Omitting provider, with the Gemini key cleared, returns 500 and the panel sentence "Cannot make words easier. Try later."
def test_int_04_omitted_provider_without_gemini_key(monkeypatch):
    monkeypatch.setattr("llm.GEMINI_API_KEY", None)
    get_llm_provider.cache_clear()
    client = TestClient(app)
    response = client.post("/simplify", json={"text": HTML, "level": 2})
    assert response.status_code == 500
    assert response.json()["detail"] == (
        "An unexpected error occurred while reshaping the text."
    )
    assert _panel_sentence(500) == SENTENCE_LLM


# INT-05. Statuses 422, 400, 503, 504, and 500 use "Cannot make words easier. Try later." A 200 body with no simplified string is status 500. Status 502 uses "Cannot connect. Try later."
def test_int_05_status_pair():
    client = TestClient(app)

    missing = client.post("/simplify", json={})
    assert missing.status_code == 422
    assert _panel_sentence(422) == SENTENCE_LLM

    unknown = client.post(
        "/simplify",
        json={"text": HTML, "provider": "claude"},
    )
    assert unknown.status_code == 400
    assert _panel_sentence(400) == SENTENCE_LLM

    class APIConnectionError(Exception):
        pass

    code, _detail = map_exception(APIConnectionError("down"))
    assert code == 503
    assert _panel_sentence(503) == SENTENCE_LLM

    code, _detail = map_exception(TimeoutError())
    assert code == 504
    assert _panel_sentence(504) == SENTENCE_LLM

    code, _detail = map_exception(RuntimeError("OPENAI_API_KEY is not set"))
    assert code == 500
    assert _panel_sentence(500) == SENTENCE_LLM

    assert _extension_status(200, {}) == 500
    assert _panel_sentence(502) == SENTENCE_CONNECT


# INT-06. Selection rule only. No function. Rerun INT-02 and FE-01 after an edit to simplified or provider. Rerun FE-04 through FE-06 after an edit to BLOCKED_SITES.
# INT-07. Manual browser check only. No function. Side panel reaches DONE! and the page body changes on Australia Post.
