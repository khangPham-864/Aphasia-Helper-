import asyncio

import pytest

from api.errors import TransformationError
from contracts.simplification import SimplifyRequest
from llm.mock import MockLLMProvider
from services.simplification_service import SimplificationService

HTML = "<p>a</p>"


class RecordingProvider:
    def __init__(self, value=HTML):
        self.value = value
        self.calls = []

    async def simplify(self, html, level=2):
        self.calls.append((html, level))
        return self.value


# BE-09. A model reply of "" or None is 503, "Model response violated schema guardrails."
def test_be_09_empty_model_output():
    payload = SimplifyRequest(text=HTML, level=2, provider="mock")

    async def run(value):
        service = SimplificationService(RecordingProvider(value))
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


# BE-20. The response simplified field is the provider's HTML, including when it differs from the input.
def test_be_20_provider_output_is_returned():
    payload = SimplifyRequest(text="<p>hard</p>", level=2, provider="mock")
    service = SimplificationService(RecordingProvider("<p>easy</p>"))
    result = asyncio.run(service.simplify(payload))
    assert result.simplified == "<p>easy</p>"


# BE-21. The service calls the provider with that HTML and that level.
def test_be_21_provider_receives_html_and_level():
    payload = SimplifyRequest(text=HTML, level=3, provider="mock")
    provider = RecordingProvider("<p>easy</p>")
    service = SimplificationService(provider)
    asyncio.run(service.simplify(payload))
    assert provider.calls == [(HTML, 3)]


# BE-22. Empty text is 400, and the provider is not called.
def test_be_22_empty_text_does_not_call_provider():
    payload = SimplifyRequest.model_construct(text="", level=2, provider="mock")
    provider = RecordingProvider()
    service = SimplificationService(provider)
    with pytest.raises(TransformationError) as caught:
        asyncio.run(service.simplify(payload))
    assert caught.value.status_code == 400
    assert caught.value.detail == "No HTML provided for simplification."
    assert provider.calls == []
