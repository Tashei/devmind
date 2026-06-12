from pydantic_settings import BaseSettings

class Settings:
    APP_NAME: str = "DevMind"
    OLLAMA_MODEL: str = "qwen2.5-code:1.5b"
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    def __init__(self):
        from dotenv import load_dotenv
        import os
        load_dotenv()
        self.APP_NAME = os.getenv("APP_NAME", self.APP_NAME)
        self.OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", self.OLLAMA_MODEL)
        self.OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", self.OLLAMA_BASE_URL)

settings = Settings()
