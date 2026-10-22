"""Error mapping (api/errors.py)."""

import pytest

import api.errors as errors
from api.errors import TransformationError, map_exception, require


def test_require_passes_when_condition_is_true():
    require(True, 400, "should not raise")


def test_require_raises_transformation_error():
    with pytest.raises(TransformationError) as info:
        require(False, 418, "custom message")
    assert info.value.status_code == 418
    assert info.value.detail == "custom message"


def test_transformation_error_keeps_its_status_and_message():
    assert map_exception(TransformationError(400, "bad input")) == (400, "bad input")


class APITimeoutError(Exception):
    """Same class name as the OpenAI SDK timeout error."""


@pytest.mark.parametrize(
    "error",
    [TimeoutError(), APITimeoutError(), Exception("Request timed out")],
)
def test_timeouts_map_to_504(error):
    status, _ = map_exception(error)
    assert status == 504


class APIConnectionError(Exception):
    """Same class name as the OpenAI SDK connection error."""


@pytest.mark.parametrize(
    "error",
    [APIConnectionError(), Exception("Host unreachable"), Exception("Failed to connect")],
)
def test_connection_failures_map_to_503(error):
    status, _ = map_exception(error)
    assert status == 503


def test_gemini_api_error_maps_to_503(monkeypatch):
    class FakeGenaiAPIError(Exception):
        pass

    monkeypatch.setattr(errors, "_genai_api_error_type", lambda: FakeGenaiAPIError)
    status, detail = map_exception(FakeGenaiAPIError("bad response"))
    assert status == 503
    assert "unusable response" in detail


def test_genai_error_type_is_found_when_library_is_installed():
    pytest.importorskip("google.genai")
    assert errors._genai_api_error_type() is not None


def test_unknown_error_maps_to_500_without_leaking_details():
    status, detail = map_exception(ValueError("secret-key-123 internal path"))
    assert status == 500
    assert "secret-key-123" not in detail
