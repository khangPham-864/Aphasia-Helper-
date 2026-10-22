"""Service guards (services/simplification_service.py)."""

import asyncio

import pytest

from api.errors import TransformationError
from conftest import FakeProvider
from contracts.simplification import SimplifyRequest
from services.simplification_service import SimplificationService


def run(coro):
    return asyncio.run(coro)


def test_returns_provider_output():
    provider = FakeProvider(result="<p>easy</p>")
    response = run(SimplificationService(provider).simplify(SimplifyRequest(text="<p>hard</p>", level=1)))
    assert response.simplified == "<p>easy</p>"


def test_passes_html_and_level_to_provider():
    provider = FakeProvider()
    run(SimplificationService(provider).simplify(SimplifyRequest(text="<p>hard</p>", level=3)))
    assert provider.calls == [("<p>hard</p>", 3)]


def test_empty_text_returns_400_without_calling_provider():
    # The API already blocks empty text; this checks the service's own guard.
    provider = FakeProvider()
    payload = SimplifyRequest.model_construct(text="", level=2, provider="mock")
    with pytest.raises(TransformationError) as info:
        run(SimplificationService(provider).simplify(payload))
    assert info.value.status_code == 400
    assert provider.calls == []


@pytest.mark.parametrize("bad_output", ["", None])
def test_empty_model_output_returns_503(bad_output):
    provider = FakeProvider(result=bad_output)
    with pytest.raises(TransformationError) as info:
        run(SimplificationService(provider).simplify(SimplifyRequest(text="<p>x</p>")))
    assert info.value.status_code == 503
