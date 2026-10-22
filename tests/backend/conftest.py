"""Shared test setup for the backend.

The tests never call a real model. Before any backend module is imported,
the API keys are set to empty strings. load_dotenv() does not override
variables that already exist, so a local .env with real keys is ignored
and no tokens are used.
"""

import os

os.environ["LLM_PROVIDER"] = "mock"
os.environ["GEMINI_API_KEY"] = ""
os.environ["OPENAI_API_KEY"] = ""

import pytest
from fastapi.testclient import TestClient

import api.routes.simplify as simplify_route
from llm import get_llm_provider
from main import app


class FakeProvider:
    """Returns a fixed value and records what it was called with."""

    def __init__(self, result="<p>simplified</p>", error=None):
        self.result = result
        self.error = error
        self.calls = []

    async def simplify(self, html, level=2):
        self.calls.append((html, level))
        if self.error is not None:
            raise self.error
        return self.result


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def use_provider(monkeypatch):
    """Make /simplify use the given fake provider instead of a real one."""

    def _use(provider):
        monkeypatch.setattr(simplify_route, "get_llm_provider", lambda name=None: provider)
        return provider

    return _use


@pytest.fixture(autouse=True)
def clear_provider_cache():
    # get_llm_provider uses lru_cache; clear it so tests do not affect each other.
    get_llm_provider.cache_clear()
    yield
    get_llm_provider.cache_clear()
