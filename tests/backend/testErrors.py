import pytest

from api.errors import TransformationError, map_exception, require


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


# BE-16. A Gemini APIError is 503, "The transformation provider returned an unusable response."
def test_be_16_genai_api_error_when_importable():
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


# BE-23. require(True, ...) raises nothing. require(False, 418, "custom message") raises 418 with that detail.
def test_be_23_require():
    require(True, 418, "custom message")
    with pytest.raises(TransformationError) as caught:
        require(False, 418, "custom message")
    assert caught.value.status_code == 418
    assert caught.value.detail == "custom message"


# BE-24. A 500 detail does not contain the exception text.
def test_be_24_500_hides_exception_text():
    status_code, detail = map_exception(ValueError("secret-key-123 internal path"))
    assert status_code == 500
    assert detail == "An unexpected error occurred while reshaping the text."
    assert "secret-key-123" not in detail
