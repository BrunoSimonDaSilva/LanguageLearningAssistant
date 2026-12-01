import os
import secrets

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.models.ChatMessage import ChatPayload
from app.services.query import query_rag

load_dotenv()

app = FastAPI(title="Language Assistant API", version="1.1.0")

allowed_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ALLOWED_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)


def verify_api_token(authorization: str | None = Header(default=None)) -> None:
    expected = os.getenv("API_AUTH_TOKEN")
    if not expected:
        return
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing bearer token")
    supplied = authorization.removeprefix("Bearer ").strip()
    if not secrets.compare_digest(supplied, expected):
        raise HTTPException(status_code=401, detail="Invalid bearer token")


@app.get("/")
def root():
    return {"message": "API Language Assistant is ready", "version": "1.1.0", "status": "healthy"}


@app.post("/chat")
def chat(payload: ChatPayload, authorization: str | None = Header(default=None)):
    verify_api_token(authorization)
    last_message = payload.messages[-1].text

    try:
        result = query_rag(last_message, payload.currentLang)
    except Exception:
        raise HTTPException(status_code=502, detail="The language model is temporarily unavailable")

    return {"response": result.get("response", "")}


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
