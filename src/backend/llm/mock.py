class MockLLMProvider:
    async def simplify(self, html: str, level: int = 2) -> str:
        return html
