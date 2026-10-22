"""Request and response validation (contracts/simplification.py)."""

import pytest
from pydantic import ValidationError

from contracts.simplification import SimplifyRequest, SimplifyResponse


def test_valid_request_uses_defaults():
    request = SimplifyRequest(text="<p>Hello</p>")
    assert request.level == 2
    assert request.provider == "gemini"


@pytest.mark.parametrize("level", [1, 2, 3])
def test_levels_one_to_three_are_accepted(level):
    assert SimplifyRequest(text="<p>x</p>", level=level).level == level


@pytest.mark.parametrize("level", [0, 4, -1])
def test_level_outside_one_to_three_is_rejected(level):
    with pytest.raises(ValidationError):
        SimplifyRequest(text="<p>x</p>", level=level)


def test_empty_text_is_rejected():
    with pytest.raises(ValidationError):
        SimplifyRequest(text="")


def test_whitespace_only_text_is_rejected():
    # Whitespace is stripped first, so "   " becomes "" and fails min_length.
    with pytest.raises(ValidationError):
        SimplifyRequest(text="   ")


def test_surrounding_whitespace_is_stripped():
    assert SimplifyRequest(text="  <p>x</p>  ").text == "<p>x</p>"


def test_unknown_fields_are_rejected():
    with pytest.raises(ValidationError):
        SimplifyRequest(text="<p>x</p>", url="https://example.com")


def test_response_rejects_unknown_fields():
    with pytest.raises(ValidationError):
        SimplifyResponse(simplified="<p>x</p>", note="extra")
