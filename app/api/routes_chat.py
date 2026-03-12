from fastapi import APIRouter
from pydantic import BaseModel

from app.services.rag_pipeline import ask_question

router = APIRouter(prefix="/chat")

class ChatRequest(BaseModel):
    question: str


@router.post("/")
def chat(req: ChatRequest):

    answer = ask_question(req.question)

    return {
        "question": req.question,
        "answer": answer
    }