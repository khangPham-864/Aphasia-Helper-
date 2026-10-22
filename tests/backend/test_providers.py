"""LLM providers and the provider factory (llm/).

The real Gemini and OpenAI clients are replaced with small fakes,
so these tests check our code around the model, not the model itself.
"""

import asyncio
from types import SimpleNamespace

import pytest

import llm
from api.errors import TransformationError
from llm import get_llm_provider
from llm.gemini import GeminiLLMProvider
from llm.gemini import strip_code_fence as gemini_strip
from llm.mock import MockLLMProvider
from llm.openai import OpenAILLMProvider
from llm.openai import strip_code_fence as openai_strip
from prompts import RULES_BY_LEVEL


def run(coro):
    return asyncio.run(coro)


# ---------- factory ----------

def test_factory_returns_mock_provider():
    assert isinstance(get_llm_provider("mock"), MockLLMProvider)


def test_factory_ignores_case_and_spaces():
    assert isinstance(get_llm_provider("  MOCK "), MockLLMProvider)


def test_factory_uses_env_default_when_name_is_empty():
    # conftest sets LLM_PROVIDER=mock
    assert isinstance(get_llm_provider(""), MockLLMProvider)


def test_factory_rejects_unknown_provider():
    with pytest.raises(TransformationError) as info:
        get_llm_provider("unknown")
    assert info.value.status_code == 400


@pytest.mark.parametrize("name, key_name", [("gemini", "GEMINI_API_KEY"), ("openai", "OPENAI_API_KEY"), ("gpt", "OPENAI_API_KEY")])
def test_factory_fails_clearly_without_api_key(monkeypatch, name, key_name):
    monkeypatch.setattr(llm, key_name, None)
    with pytest.raises(RuntimeError, match=key_name):
        get_llm_provider(name)


def test_mock_provider_returns_input_unchanged():
    assert run(MockLLMProvider().simplify("<p>same</p>", 1)) == "<p>same</p>"


# ---------- strip_code_fence ----------

@pytest.mark.parametrize("strip", [gemini_strip, openai_strip])
@pytest.mark.parametrize(
    "raw, expected",
    [
        ("```html\n<p>hi</p>\n```", "<p>hi</p>"),
        ("```\n<p>hi</p>\n```", "<p>hi</p>"),
        ("  <p>hi</p>  ", "<p>hi</p>"),
        ("<p>no fence</p>", "<p>no fence</p>"),
    ],
)
def test_strip_code_fence(strip, raw, expected):
    assert strip(raw) == expected


# ---------- Gemini provider with a fake client ----------

def make_gemini(response_text):
    sent = {}

    async def generate_content(model, contents):
        sent["model"] = model
        sent["prompt"] = contents
        return SimpleNamespace(text=response_text)

    provider = GeminiLLMProvider.__new__(GeminiLLMProvider)
    provider._model = "test-model"
    provider._client = SimpleNamespace(aio=SimpleNamespace(models=SimpleNamespace(generate_content=generate_content)))
    return provider, sent


@pytest.mark.parametrize("level", [1, 2, 3])
def test_gemini_builds_prompt_from_level_rules(level):
    provider, sent = make_gemini("```html\n<p>easy</p>\n```")
    result = run(provider.simplify("<p>source page</p>", level))
    assert result == "<p>easy</p>"
    assert sent["model"] == "test-model"
    assert RULES_BY_LEVEL[level] in sent["prompt"]
    assert "<p>source page</p>" in sent["prompt"]


def test_gemini_empty_response_becomes_empty_string():
    provider, _ = make_gemini(None)
    assert run(provider.simplify("<p>x</p>", 2)) == ""


def test_gemini_constructor_creates_client_with_key():
    pytest.importorskip("google.genai")
    provider = GeminiLLMProvider(api_key="fake-key-for-test", model="m")
    assert provider._model == "m"


# ---------- OpenAI provider with a fake client ----------

def test_openai_builds_prompt_and_strips_fence():
    sent = {}

    async def create(model, messages, temperature):
        sent.update(model=model, messages=messages, temperature=temperature)
        message = SimpleNamespace(content="```html\n<p>easy</p>\n```")
        return SimpleNamespace(choices=[SimpleNamespace(message=message)])

    provider = OpenAILLMProvider(api_key="fake-key-for-test", model="test-model")
    provider._client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))

    result = run(provider.simplify("<p>source page</p>", 1))
    assert result == "<p>easy</p>"
    assert sent["model"] == "test-model"
    assert RULES_BY_LEVEL[1] in sent["messages"][0]["content"]
