import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from contracts.simplification import SimplifyRequest, SimplifyResponse
from main import app

HTML = "<p>a</p>"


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


# BE-17. Surrounding spaces are stripped, so "  <p>x</p>  " is stored as "<p>x</p>".
def test_be_17_text_is_stripped():
    payload = SimplifyRequest(text="  <p>x</p>  ")
    assert payload.text == "<p>x</p>"


# BE-18. SimplifyResponse rejects an extra field.
def test_be_18_response_rejects_extra_field():
    with pytest.raises(ValidationError):
        SimplifyResponse.model_validate({"simplified": HTML, "note": "x"})


# BE-19. Level -1 is rejected.
def test_be_19_negative_level_rejected():
    with pytest.raises(ValidationError):
        SimplifyRequest(text=HTML, level=-1)
