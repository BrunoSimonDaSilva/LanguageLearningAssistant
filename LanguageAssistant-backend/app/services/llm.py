import os

from dotenv import load_dotenv
from llama_index.core import Settings
from llama_index.llms.litellm import LiteLLM

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("GROQ_API_KEY is required. Copy .env.example to .env and set the key.")

llm = LiteLLM(
    model=os.getenv("LLM_MODEL", "groq/llama-3.3-70b-versatile"),
    api_key=api_key,
    temperature=0.2,
    max_tokens=2048,
)

Settings.llm = llm