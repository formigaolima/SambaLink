"""SambaLink API starter. OpenAI credentials remain server-side."""

import os
from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from openai import OpenAI

from events import router as events_router

app = FastAPI(title="SambaLink API", version="0.2.0")
app.include_router(events_router)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    language: Optional[str] = Field(default="pt", max_length=10)


@app.get("/health")
def health():
    return {"status": "ok", "service": "sambalink-api"}


@app.post("/ai/chat")
def ai_chat(request: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="AI service is not configured yet.")

    try:
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=(
                "You are SambaLink AI, a helpful multilingual assistant for Brazilian and "
                "European music, culture, community events, and project information. "
                "Reply in the user's requested language. Do not invent event details."
            ),
            input=f"Preferred response language: {request.language}.\n\n{request.message}",
        )
        return {"reply": response.output_text, "language": request.language}
    except Exception:
        # Do not expose provider errors, credentials, or internal details to clients.
        raise HTTPException(status_code=502, detail="The AI service could not complete the request.")
