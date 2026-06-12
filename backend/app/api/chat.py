from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.ai_service import AIService

router = APIRouter()
ai_service = AIService()
@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = ai_service.ask(request.message)
        return ChatResponse(reply=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))