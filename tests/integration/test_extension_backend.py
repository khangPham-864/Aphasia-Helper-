from pathlib import Path

from fastapi.testclient import TestClient

from contracts.simplification import SimplifyRequest, SimplifyResponse
from main import app

ROOT = Path(__file__).resolve().parents[2]
BACKGROUND = ROOT / "src" / "frontend" / "ChromeExtension" / "background.js"


# INT-08. The keys background.js sends are the keys the API accepts, and simplified is the key it reads.
def test_int_08_fields_match():
    source = BACKGROUND.read_text(encoding="utf-8")
    assert "JSON.stringify({ text: message.text, level, provider })" in source
    assert "data.simplified" in source
    assert set(SimplifyRequest.model_fields) == {"text", "level", "provider"}
    assert set(SimplifyResponse.model_fields) == {"simplified"}

    client = TestClient(app)
    response = client.post(
        "/simplify",
        json={"text": "<p>a</p>", "level": 2, "provider": "mock"},
    )
    assert response.status_code == 200
    assert set(response.json()) == {"simplified"}


# INT-09. A 250000-character body comes back whole. A second call does not depend on the first.
def test_int_09_large_body_is_stateless():
    client = TestClient(app)
    first = "a" * 250000
    second = "<p>b</p>"
    for text in (first, second):
        response = client.post(
            "/simplify",
            json={"text": text, "level": 2, "provider": "mock"},
        )
        assert response.status_code == 200
        assert response.json() == {"simplified": text}
