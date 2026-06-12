from fastapi import FastAPI
from app.core.config import settings
from app.api import chat

app = FastAPI(title=settings.APP_NAME)

app.include_router(chat.router, prefix="/api")

@app.get("/")
def root():
    return {"app": settings.APP_NAME, "status": "running"}

@app.get("/health")
def health():
    return {"status": "ok"}