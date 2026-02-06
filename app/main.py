from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Mitra Core")

class PerceptionRequest(BaseModel):
    user_input: str
    screen_text: Optional[str] = None
    emotion_score: Optional[float] = 0.5  # 0 (Sad) to 1 (Happy)

@app.post("/perceive")
async def perceive(request: PerceptionRequest):
    # 1. Search Local Memory (RAG)
    # 2. Analyze Emotion + Screen Context
    # 3. Generate Mitra's Response
    return {
        "mitra_response": f"I see you're working on the {request.screen_text} logic. Need a hand with the RAG part?",
        "suggested_action": "Open Documentation"
    }