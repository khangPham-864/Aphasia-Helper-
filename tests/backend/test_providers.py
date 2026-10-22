import asyncio

import pytest

from llm import get_llm_provider
from llm.gemini import GeminiLLMProvider
from llm.gemini import strip_code_fence as gemini_strip
from llm.mock import MockLLMProvider
from llm.openai import OpenAILLMProvider
from llm.openai import strip_code_fence as openai_strip
from prompts import HTML_USER_PROMPT_TEMPLATE, RULES_BY_LEVEL

HTML = "<p>a</p>"


# BE-08. MockLLMProvider returns the same HTML at levels 1, 2, and 3.
def test_be_08_mock_ignores_level():
    provider = MockLLMProvider()

    async def run():
        outputs = []
        for level in (1, 2, 3):
            outputs.append(await provider.simplify(HTML, level))
        return outputs

    assert asyncio.run(run()) == [HTML, HTML, HTML]


# BE-30. "mock", "  MOCK ", and "" select the mock. "" follows LLM_PROVIDER.
def test_be_30_factory_names(monkeypatch):
    monkeypatch.setattr("llm.LLM_PROVIDER", "mock")
    get_llm_provider.cache_clear()
    for name in ("mock", "  MOCK ", ""):
        assert isinstance(get_llm_provider(name), MockLLMProvider)


# BE-31. gemini, openai, and gpt with a missing key raise RuntimeError naming that key.
def test_be_31_missing_key_names_the_key(monkeypatch):
    monkeypatch.setattr("llm.GEMINI_API_KEY", None)
    monkeypatch.setattr("llm.OPENAI_API_KEY", None)
    get_llm_provider.cache_clear()

    with pytest.raises(RuntimeError, match="GEMINI_API_KEY"):
        get_llm_provider("gemini")
    with pytest.raises(RuntimeError, match="OPENAI_API_KEY"):
        get_llm_provider("openai")
    with pytest.raises(RuntimeError, match="OPENAI_API_KEY"):
        get_llm_provider("gpt")


# BE-32. Both fence strippers remove an html fence, a plain fence, and surrounding spaces. A bare <p> stays.
def test_be_32_strip_code_fence():
    fenced = (
        ("```html\n<p>a</p>\n```", "<p>a</p>"),
        ("```\n<p>a</p>\n```", "<p>a</p>"),
        ("  ```html\n<p>a</p>\n```  ", "<p>a</p>"),
        ("<p>a</p>", "<p>a</p>"),
    )
    for raw, expected in fenced:
        assert gemini_strip(raw) == expected
        assert openai_strip(raw) == expected


class _GeminiReply:
    def __init__(self, text):
        self.text = text


class _GeminiModels:
    def __init__(self):
        self.prompts = []
        self.reply = "```html\n<p>z</p>\n```"

    async def generate_content(self, model, contents):
        self.prompts.append(contents)
        return _GeminiReply(self.reply)


class _GeminiClient:
    def __init__(self, models):
        self.aio = type("Aio", (), {"models": models})()


# BE-33. The Gemini prompt contains that level's rules and the page HTML. The fence is stripped. A None reply becomes "".
def test_be_33_gemini_prompt(monkeypatch):
    models = _GeminiModels()
    monkeypatch.setattr(
        "google.genai.Client",
        lambda *args, **kwargs: _GeminiClient(models),
    )
    provider = GeminiLLMProvider(api_key="test-key", model="fake")

    for level in (1, 2, 3):
        models.reply = "```html\n<p>z</p>\n```"
        output = asyncio.run(provider.simplify("<p>page</p>", level))
        assert output == "<p>z</p>"
        expected = HTML_USER_PROMPT_TEMPLATE.format(
            rules=RULES_BY_LEVEL[level],
            content="<p>page</p>",
        )
        assert models.prompts[-1] == expected

    models.reply = None
    assert asyncio.run(provider.simplify("<p>page</p>", 1)) == ""


class _OpenAIMessage:
    def __init__(self, content):
        self.content = content


class _OpenAIChoice:
    def __init__(self, content):
        self.message = _OpenAIMessage(content)


class _OpenAIResponse:
    def __init__(self, content):
        self.choices = [_OpenAIChoice(content)]


class _OpenAICompletions:
    def __init__(self):
        self.sent = []

    async def create(self, **kwargs):
        self.sent.append(kwargs)
        return _OpenAIResponse("```html\n<p>z</p>\n```")


class _OpenAIClient:
    def __init__(self, completions):
        self.chat = type("Chat", (), {"completions": completions})()


# BE-34. The OpenAI message contains level 1's rules, and the returned HTML is the text inside the fence.
def test_be_34_openai_prompt(monkeypatch):
    completions = _OpenAICompletions()
    monkeypatch.setattr(
        "llm.openai.AsyncOpenAI",
        lambda **kwargs: _OpenAIClient(completions),
    )
    provider = OpenAILLMProvider(api_key="test-key", model="fake")
    output = asyncio.run(provider.simplify("<p>page</p>", 1))
    assert output == "<p>z</p>"
    content = completions.sent[0]["messages"][0]["content"]
    assert RULES_BY_LEVEL[1] in content
    assert "<p>page</p>" in content
