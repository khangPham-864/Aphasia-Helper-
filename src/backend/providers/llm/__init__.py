from core.config import LLM_PROVIDER, OPENAI_API_KEY
from providers.llm.base import LLMProvider
from providers.llm.mock import MockLLMProvider
from providers.llm.openai import OpenAILLMProvider


def get_llm_provider() -> LLMProvider:
    if LLM_PROVIDER == "mock":
        return MockLLMProvider()
    if LLM_PROVIDER == "openai":
        return OpenAILLMProvider(api_key=OPENAI_API_KEY)
    raise RuntimeError(f"Unsupported LLM_PROVIDER: {LLM_PROVIDER}")
