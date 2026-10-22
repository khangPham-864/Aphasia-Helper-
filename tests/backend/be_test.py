import asyncio

import pytest
from fastapi.testclient import TestClient

from api.errors import TransformationError, map_exception
from contracts.simplification import SimplifyRequest
from llm import get_llm_provider
from llm.mock import MockLLMProvider
from main import app
from services.simplification_service import SimplificationService

HTML = "<p>a</p>"


@pytest.fixture(autouse=True)
def _clear_provider_cache():
    get_llm_provider.cache_clear()
    yield
    get_llm_provider.cache_clear()


# BE-01. GET / and GET /health return 200 and {"status":"ok","mode":"stateless"}.
def test_be_01_health():
    client = TestClient(app)
    for path in ("/", "/health"):
        response = client.get(path)
        assert response.status_code == 200
        assert response.json() == {"status": "ok", "mode": "stateless"}


# BE-02. One character of text, with level and provider omitted, becomes level 2 and provider gemini.
def test_be_02_defaults():
    payload = SimplifyRequest(text="a")
    assert payload.level == 2
    assert payload.provider == "gemini"


# BE-03. Level 1 and level 3 are accepted.
def test_be_03_level_bounds_accepted():
    assert SimplifyRequest(text="a", level=1).level == 1
    assert SimplifyRequest(text="a", level=3).level == 3


# BE-04. Level 0 and level 4 are rejected with 422.
def test_be_04_level_bounds_rejected():
    client = TestClient(app)
    for level in (0, 4):
        response = client.post("/simplify", json={"text": HTML, "level": level})
        assert response.status_code == 422


# BE-05. text "" and text "   " are rejected with 422.
def test_be_05_empty_text_rejected():
    client = TestClient(app)
    for text in ("", "   "):
        response = client.post("/simplify", json={"text": text})
        assert response.status_code == 422


# BE-06. An extra JSON field is rejected with 422.
def test_be_06_extra_field_rejected():
    client = TestClient(app)
    response = client.post("/simplify", json={"text": HTML, "note": "x"})
    assert response.status_code == 422


# BE-07. provider "claude" returns 400, detail "Unsupported LLM provider requested: claude".
def test_be_07_unknown_provider():
    client = TestClient(app)
    response = client.post(
        "/simplify",
        json={"text": HTML, "provider": "claude"},
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Unsupported LLM provider requested: claude"


# BE-08. MockLLMProvider returns the same HTML at levels 1, 2, and 3.
def test_be_08_mock_ignores_level():
    provider = MockLLMProvider()

    async def run():
        outputs = []
        for level in (1, 2, 3):
            outputs.append(await provider.simplify(HTML, level))
        return outputs

    assert asyncio.run(run()) == [HTML, HTML, HTML]


# BE-09. A model reply of "" or None is 503, "Model response violated schema guardrails."
def test_be_09_empty_model_output():
    payload = SimplifyRequest(text=HTML, level=2, provider="mock")

    class Blank:
        def __init__(self, value):
            self._value = value

        async def simplify(self, html, level=2):
            return self._value

    async def run(value):
        service = SimplificationService(Blank(value))
        await service.simplify(payload)

    for value in ("", None):
        with pytest.raises(TransformationError) as caught:
            asyncio.run(run(value))
        assert caught.value.status_code == 503
        assert caught.value.detail == "Model response violated schema guardrails."


# BE-10. Empty text that bypasses validation is 400, "No HTML provided for simplification."
def test_be_10_empty_text_on_the_service():
    payload = SimplifyRequest.model_construct(text="", level=2, provider="mock")
    service = SimplificationService(MockLLMProvider())
    with pytest.raises(TransformationError) as caught:
        asyncio.run(service.simplify(payload))
    assert caught.value.status_code == 400
    assert caught.value.detail == "No HTML provided for simplification."


# BE-11. map_exception keeps a TransformationError's own status and detail.
def test_be_11_transformation_error_passthrough():
    status_code, detail = map_exception(
        TransformationError(400, "No HTML provided for simplification.")
    )
    assert status_code == 400
    assert detail == "No HTML provided for simplification."


# BE-12. TimeoutError and Exception("timed out") are 504, "The transformation provider timed out."
def test_be_12_timeout():
    for error in (TimeoutError(), Exception("timed out")):
        status_code, detail = map_exception(error)
        assert status_code == 504
        assert detail == "The transformation provider timed out."


# BE-13. APIConnectionError, or a message containing "unreachable", is 503, "The transformation provider could not be reached."
def test_be_13_connection():
    class APIConnectionError(Exception):
        pass

    for error in (APIConnectionError("no"), Exception("host unreachable")):
        status_code, detail = map_exception(error)
        assert status_code == 503
        assert detail == "The transformation provider could not be reached."


# BE-14. A missing OpenAI key is 500, "An unexpected error occurred while reshaping the text."
def test_be_14_missing_key():
    status_code, detail = map_exception(
        RuntimeError("OPENAI_API_KEY is not set in environment variables.")
    )
    assert status_code == 500
    assert detail == "An unexpected error occurred while reshaping the text."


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


# BE-16. A Gemini APIError is 503, "The transformation provider returned an unusable response."
def test_be_genai_api_error_when_importable():
    from api.errors import _genai_api_error_type

    api_error = _genai_api_error_type()
    if api_error is None:
        pytest.skip("google.genai APIError is not importable")
    try:
        error = api_error(500, {"message": "unavailable"})
    except TypeError:
        error = api_error("unavailable")
    status_code, detail = map_exception(error)
    assert status_code == 503
    assert detail == "The transformation provider returned an unusable response."
