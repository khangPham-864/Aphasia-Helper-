import pytest
from fastapi.testclient import TestClient

from main import app

HTML = "<p>a</p>"


class RecordingProvider:
    def __init__(self, value=HTML, error=None):
        self.value = value
        self.error = error
        self.calls = []

    async def simplify(self, html, level=2):
        self.calls.append((html, level))
        if self.error is not None:
            raise self.error
        return self.value


def _route(monkeypatch, provider):
    monkeypatch.setattr(
        "api.routes.simplify.get_llm_provider",
        lambda _name=None: provider,
    )
    return TestClient(app)


# BE-01. GET / and GET /health return 200 and {"status":"ok","mode":"stateless"}.
def test_be_01_health():
    client = TestClient(app)
    for path in ("/", "/health"):
        response = client.get(path)
        assert response.status_code == 200
        assert response.json() == {"status": "ok", "mode": "stateless"}


# BE-07. provider "claude" returns 400, detail "Unsupported LLM provider requested: claude".
def test_be_07_unknown_provider():
    client = TestClient(app)
    response = client.post(
        "/simplify",
        json={"text": HTML, "provider": "claude"},
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Unsupported LLM provider requested: claude"


# BE-15. POST /simplify with provider mock returns 200 and {"simplified": "<p>a</p>"}, with no detail.
def test_be_15_mock_route():
    client = TestClient(app)
    response = client.post(
        "/simplify",
        json={"text": HTML, "level": 2, "provider": "mock"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body == {"simplified": HTML}
    assert "detail" not in body


# BE-25. A 422 request does not call the provider.
def test_be_25_invalid_request_does_not_call_provider(monkeypatch):
    provider = RecordingProvider()
    client = _route(monkeypatch, provider)
    bodies = (
        {"text": ""},
        {"text": "   "},
        {"text": HTML, "level": 0},
        {"text": HTML, "level": 4},
        {"text": HTML, "note": "x"},
        {},
    )
    for body in bodies:
        response = client.post("/simplify", json=body)
        assert response.status_code == 422
    assert provider.calls == []


# BE-26. POST /simplify passes the HTML and the level through to the provider.
def test_be_26_route_passes_level(monkeypatch):
    provider = RecordingProvider("<p>easy</p>")
    client = _route(monkeypatch, provider)
    response = client.post(
        "/simplify",
        json={"text": HTML, "level": 1, "provider": "mock"},
    )
    assert response.status_code == 200
    assert response.json()["simplified"] == "<p>easy</p>"
    assert provider.calls == [(HTML, 1)]


# BE-27. On the route, TimeoutError is 504, ConnectionError is 503, RuntimeError is 500, and an empty model string is 503.
def test_be_27_provider_failures_on_the_route(monkeypatch):
    cases = (
        (TimeoutError(), 504, "The transformation provider timed out."),
        (
            ConnectionError("connection failed"),
            503,
            "The transformation provider could not be reached.",
        ),
        (
            RuntimeError("boom"),
            500,
            "An unexpected error occurred while reshaping the text.",
        ),
    )
    for error, status_code, detail in cases:
        provider = RecordingProvider(error=error)
        client = _route(monkeypatch, provider)
        response = client.post(
            "/simplify",
            json={"text": HTML, "level": 2, "provider": "mock"},
        )
        assert response.status_code == status_code
        assert response.json()["detail"] == detail

    empty = RecordingProvider("")
    client = _route(monkeypatch, empty)
    response = client.post(
        "/simplify",
        json={"text": HTML, "level": 2, "provider": "mock"},
    )
    assert response.status_code == 503
    assert response.json()["detail"] == "Model response violated schema guardrails."


# BE-28. A missing Gemini key is 500, and the detail does not contain GEMINI_API_KEY.
def test_be_28_missing_gemini_key_hides_the_name(monkeypatch):
    monkeypatch.setattr("llm.GEMINI_API_KEY", None)
    client = TestClient(app)
    response = client.post(
        "/simplify",
        json={"text": HTML, "level": 2, "provider": "gemini"},
    )
    assert response.status_code == 500
    detail = response.json()["detail"]
    assert detail == "An unexpected error occurred while reshaping the text."
    assert "GEMINI_API_KEY" not in detail


# BE-29. A chrome-extension preflight allows origin * and does not allow credentials.
def test_be_29_cors_preflight():
    client = TestClient(app)
    response = client.options(
        "/simplify",
        headers={
            "Origin": "chrome-extension://abc",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Content-Type",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "*"
    assert response.headers.get("access-control-allow-credentials") != "true"
