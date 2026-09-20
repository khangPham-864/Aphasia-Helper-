from typing import Protocol


class LLMProvider(Protocol):
    async def simplify(self, html: str, level: int = 2) -> str:
        ...
