import re

from prompts import HTML_RULES_BY_LEVEL, HTML_USER_PROMPT_TEMPLATE

_GEMINI_HTTP_TIMEOUT_MS = 240000


def strip_code_fence(text: str) -> str:
    match = re.match(r"^```(?:html)?\s*\n(.*)\n```$", text.strip(), re.DOTALL)
    return match.group(1).strip() if match else text.strip()


class GeminiLLMProvider:
    def __init__(self, api_key: str | None = None, model: str | None = None):
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY is not set in environment variables.")
        from google import genai
        from google.genai import types

        self._model = model or "gemini-3.5-flash"
        self._client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=_GEMINI_HTTP_TIMEOUT_MS),
        )

    async def simplify(self, html: str, level: int) -> str:
        # Get the corresponding rules for the level (default to Level 2 if not found)
        rules = HTML_RULES_BY_LEVEL.get(level, HTML_RULES_BY_LEVEL[2])
        
        prompt = HTML_USER_PROMPT_TEMPLATE.format(
            level=level, 
            rules=rules, 
            content=html
        )
        
        response = await self._client.aio.models.generate_content(
            model=self._model,
            contents=prompt,
        )
        return strip_code_fence(response.text or "")
