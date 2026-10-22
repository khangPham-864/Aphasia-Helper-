import sys
from pathlib import Path

import pytest

BACKEND = Path(__file__).resolve().parents[2] / "src" / "backend"
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))


@pytest.fixture(autouse=True)
def _clear_provider_cache():
    from llm import get_llm_provider

    get_llm_provider.cache_clear()
    yield
    get_llm_provider.cache_clear()
