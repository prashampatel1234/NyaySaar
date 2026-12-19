from pydantic import BaseModel
from fastapi import APIRouter, Depends
from app.auth.auth_guard import get_current_user
from app.models.user import User
from app.rag.generate import generate_summary
from app.rag.retrieval import retrieve_documents

router = APIRouter()

class SummaryRequest(BaseModel):
    doc_id: str

@router.post("/summary")
async def summarize(
    data: SummaryRequest,
    current_user: User = Depends(get_current_user),
):
    doc_id = data.doc_id

    #Retrieve document chunks (higher top_k for fuller document coverage)
    docs = retrieve_documents("summarize this document", doc_id, top_k=12)

    if not docs:
        return {
            "summary": "No document content found.",
            "verdict": "Unable to determine verdict."
        }

    text = "\n".join(docs)

    #Generate summary
    result = await generate_summary(text)

    return result