from core.config import GEMINI_API_KEY, GEMINI_MODEL, LLM_PROVIDER
from llm.base import LLMProvider
from llm.gemini import GeminiLLMProvider
from llm.mock import MockLLMProvider


def get_llm_provider() -> LLMProvider:
    if LLM_PROVIDER == "mock":
        return MockLLMProvider()
    if LLM_PROVIDER == "gemini":
        return GeminiLLMProvider(api_key=GEMINI_API_KEY, model=GEMINI_MODEL)
    raise RuntimeError(f"Unsupported LLM_PROVIDER: {LLM_PROVIDER}")
