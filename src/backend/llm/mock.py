class MockLLMProvider:
    async def simplify(self, html: str) -> str:
        return html
