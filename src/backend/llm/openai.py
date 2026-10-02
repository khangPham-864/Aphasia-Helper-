import re
from openai import AsyncOpenAI

# 引入你们现在的系统提示词和等级规则
from prompts import HTML_USER_PROMPT_TEMPLATE, RULES_BY_LEVEL

def strip_code_fence(text: str) -> str:
    match = re.match(r"^```(?:html)?\s*\n(.*)\n```$", text.strip(), re.DOTALL)
    return match.group(1).strip() if match else text.strip()

class OpenAILLMProvider:
    def __init__(self, api_key: str | None = None, model: str | None = None):
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is not set in environment variables.")
        self._model = model or "gpt-4o-mini"
        self._client = AsyncOpenAI(api_key=api_key)

    async def simplify(self, html: str, level: int = 2) -> str:
        # 获取对应等级的规则 (和 Gemini 逻辑完全一致)
        rules = RULES_BY_LEVEL[level]
        prompt = HTML_USER_PROMPT_TEMPLATE.format(rules=rules, content=html)

        # 调用 OpenAI 的 Chat Completions API
        response = await self._client.chat.completions.create(
            model=self._model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.1
        )
        
        return strip_code_fence(response.choices[0].message.content or "")