from typing import Literal

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    text: str = Field(min_length=1, max_length=4000)


class ChatPayload(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=50)
    currentLang: Literal["en", "ja"]