from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

class Message(BaseModel):
    role: str
    content: str

class ConversationRequest(BaseModel):
    messages: list[Message]
    