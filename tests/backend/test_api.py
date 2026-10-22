"""HTTP endpoints (main.py, api/routes/)."""

import pytest

import llm
from conftest import FakeProvider


# ---------- health ----------

@pytest.mark.parametrize("path", ["/", "/health"])
def test_health_endpoints(client, path):
    response = client.get(path)
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "mode": "stateless"}


# ---------- /simplify: success ----------

def test_simplify_with_mock_provider_returns_html(client):
    # The real mock provider returns the input unchanged.
    response = client.post("/simplify", json={"text": "<p>Hello</p>", "level": 2, "provider": "mock"})
    assert response.status_code == 200
    assert response.json() == {"simplified": "<p>Hello</p>"}


def test_simplify_sends_level_to_provider(client, use_provider):
    provider = use_provider(FakeProvider(result="<p>easy</p>"))
    response = client.post("/simplify", json={"text": "<p>hard</p>", "level": 1})
    assert response.status_code == 200
    assert response.json()["simplified"] == "<p>easy</p>"
    assert provider.calls == [("<p>hard</p>", 1)]


# ---------- /simplify: bad input ----------

@pytest.mark.parametrize(
    "body",
    [
        {"text": ""},
        {"text": "   "},
        {"text": "<p>x</p>", "level": 0},
        {"text": "<p>x</p>", "level": 4},
        {"text": "<p>x</p>", "unexpected": True},
        {},
    ],
)
def test_invalid_requests_return_422(client, use_provider, body):
    provider = use_provider(FakeProvider())
    response = client.post("/simplify", json=body)
    assert response.status_code == 422
    assert provider.calls == []  # the model is never called


def test_unsupported_provider_returns_400(client):
    response = client.post("/simplify", json={"text": "<p>x</p>", "provider": "not-a-model"})
    assert response.status_code == 400
    assert "Unsupported LLM provider" in response.json()["detail"]


# ---------- /simplify: provider failures ----------

@pytest.mark.parametrize(
    "error, expected_status",
    [
        (TimeoutError("timed out"), 504),
        (ConnectionError("could not connect"), 503),
        (RuntimeError("something broke"), 500),
    ],
)
def test_provider_errors_become_clean_http_errors(client, use_provider, error, expected_status):
    use_provider(FakeProvider(error=error))
    response = client.post("/simplify", json={"text": "<p>x</p>"})
    assert response.status_code == expected_status
    assert "detail" in response.json()


def test_empty_model_output_returns_503_not_200(client, use_provider):
    # The API must never return 200 with an empty page.
    use_provider(FakeProvider(result=""))
    response = client.post("/simplify", json={"text": "<p>x</p>"})
    assert response.status_code == 503


def test_missing_api_key_returns_error_without_leaking_key_name(client, monkeypatch):
    monkeypatch.setattr(llm, "GEMINI_API_KEY", None)
    response = client.post("/simplify", json={"text": "<p>x</p>", "provider": "gemini"})
    assert response.status_code == 500
    assert "GEMINI_API_KEY" not in response.json()["detail"]


# ---------- privacy / CORS ----------

def test_cors_allows_extension_without_credentials(client):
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
    assert "access-control-allow-credentials" not in response.headers
