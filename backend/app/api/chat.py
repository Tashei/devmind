from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse, ConversationRequest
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

@router.post("/conversation", response_model=ChatResponse)
async def conversation(request: ConversationRequest):
    try:
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        response = ai_service.chat(messages)
        return ChatResponse(reply=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))