from functools import lru_cache

from core.config import (
    GEMINI_API_KEY, 
    GEMINI_MODEL, 
    LLM_PROVIDER,
    OPENAI_API_KEY,   
    OPENAI_MODEL      
)
from llm.base import LLMProvider
from llm.gemini import GeminiLLMProvider
from llm.mock import MockLLMProvider
from llm.openai import OpenAILLMProvider   
from api.errors import TransformationError 
# use lru_cache to cache instantiated objects, avoiding re-establishing Clients with network timeouts on every request
@lru_cache(maxsize=4)
def get_llm_provider(provider_name: str | None = None) -> LLMProvider:
    target_provider = (provider_name or LLM_PROVIDER).strip().lower()

    if target_provider == "mock":
        return MockLLMProvider()
        
    if target_provider == "gemini":
        return GeminiLLMProvider(api_key=GEMINI_API_KEY, model=GEMINI_MODEL)
        
    if target_provider in ("openai", "gpt"):
        return OpenAILLMProvider(api_key=OPENAI_API_KEY, model=OPENAI_MODEL)

    raise TransformationError(400, f"Unsupported LLM provider requested: {target_provider}")