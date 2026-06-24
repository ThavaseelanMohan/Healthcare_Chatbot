from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class Query(BaseModel):
    question: str

@router.post("/chat")
async def chat(query: Query):

    # TEMP SAFE RESPONSE (no FAISS / no LLM yet)
    return {
        "answer": f"You asked: {query.question}",
        "citations": []
    }