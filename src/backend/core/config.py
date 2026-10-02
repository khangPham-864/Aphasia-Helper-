import os
from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock").strip().lower()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash").strip()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()

print(f"[config] LLM_PROVIDER={LLM_PROVIDER!r}  GEMINI_MODEL={GEMINI_MODEL!r}  GEMINI_API_KEY set={bool(GEMINI_API_KEY)} OPENAI_API_KEY set={bool(OPENAI_API_KEY)}")