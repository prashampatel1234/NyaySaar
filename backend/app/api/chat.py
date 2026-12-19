from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.auth.auth_guard import get_current_user
from app.models.user import User
from app.rag.rag_pipeline import ask

router = APIRouter()

class ChatRequest(BaseModel):
    question: str
    persona: str = "citizen"
    doc_id: str

@router.post("/chat")
async def chat(
    data: ChatRequest,
    current_user: User = Depends(get_current_user),
):
    # Scope memory per user and per document
    session_id = f"{current_user.id}:{data.doc_id}"

    answer = await ask(
        query=data.question,
        session_id=session_id,
        doc_id=data.doc_id,
        persona=data.persona,
    )

    return {
        "answer": answer
    }