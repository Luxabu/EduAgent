# shared/config.py
import os

class Config:
    # Ollama - DÙNG ĐÚNG TÊN MODEL
    MODEL_NAME = os.getenv("MODEL_NAME", "qwen2.5:7b")  
    OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
    
    # Database
    DB_PATH = "data/chat_history.db"
    
    # Vector DB
    VECTOR_DB_PATH = "data/faiss_index"
    
    # App
    APP_NAME = "EduMate - AI Learning Assistant"
    APP_ICON = "📚"