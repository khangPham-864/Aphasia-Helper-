from typing import Protocol


class LLMProvider(Protocol):
    async def simplify(self, html: str, level: int) -> str:
        ...
