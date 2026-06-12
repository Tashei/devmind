from app.core.config import settings
import ollama
class AIService:
    def ask(self, prompt: str) -> str:
        try:
            response=ollama.chat(
                model=settings.OLLAMA_MODEL,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.message.content
        except Exception as e:
            raise Exception(f"AI service error: {e} ")
    def chat(self, messages: list[dict]) -> str:
        try:
            response=ollama.chat(
                model=settings.OLLAMA_MODEL,
                messages=messages
            )
            return response.message.content
        except Exception as e:
            raise Exception(f"AI service error: {e} ")