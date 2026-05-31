# api/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uuid 
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shared.llm import call_llm
from shared.memory import Memory
from api.routes.explain import handle_explain
from api.routes.quiz import handle_quiz
from api.routes.path import handle_path

# ========== KHỞI TẠO ==========
app = FastAPI(
    title="EduMate API",
    description="AI Learning Assistant API",
    version="1.0.0"
)

# CORS cho phép frontend gọi
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Khởi tạo memory (dùng chung)
memory = Memory()

# ========== REQUEST MODELS ==========
class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    education_level: Optional[str] = None

class ChatResponse(BaseModel):
    reply: str
    intent: str
    session_id: str

class ExplainRequest(BaseModel):
    topic: str
    level: str = "dễ hiểu"

class QuizRequest(BaseModel):
    topic: str
    num_questions: int = 3

class PathRequest(BaseModel):
    goal: str
    days: int = 7

# ========== RULE-BASED CLASSIFIER ==========
def classify_intent(user_input: str) -> str:
    text = user_input.lower()
    
    explain_keywords = ["giải thích", "là gì", "thế nào", "tại sao", "định nghĩa", "khái niệm"]
    if any(kw in text for kw in explain_keywords):
        return "explain"
    
    quiz_keywords = ["trắc nghiệm", "câu hỏi", "đề", "quiz", "bài tập", "kiểm tra"]
    if any(kw in text for kw in quiz_keywords):
        return "quiz"
    
    path_keywords = ["lộ trình", "kế hoạch", "học trong", "bao lâu", "làm thế nào để học"]
    if any(kw in text for kw in path_keywords):
        return "path"
    
    return "explain"

# ========== API ENDPOINTS ==========
@app.get("/")
async def root():
    return {"message": "EduMate API is running", "status": "healthy"}

@app.get("/health")
async def health():
    """Kiểm tra kết nối Ollama"""
    try:
        test_response = call_llm("Nói 'OK'")
        return {"status": "ok", "ollama": "connected"}
    except Exception as e:
        return {"status": "error", "ollama": "disconnected", "error": str(e)}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Endpoint chính cho chat - tự phân loại intent"""
    
    # Tạo session_id nếu chưa có
    session_id = request.session_id or str(uuid.uuid4())
    
    # Lưu tin nhắn user
    memory.add_message(session_id, "user", request.message)
    
    # Phân loại intent
    intent = classify_intent(request.message)
    
    # Gọi handler phù hợp
    if intent == "explain":
        reply = handle_explain(request.message)
    elif intent == "quiz":
        reply = handle_quiz(request.message)
    elif intent == "path":
        reply = handle_path(request.message)
    else:
        reply = handle_explain(request.message)
    
    # Lưu phản hồi
    memory.add_message(session_id, "assistant", reply, intent)
    
    return ChatResponse(
        reply=reply,
        intent=intent,
        session_id=session_id
    )

@app.post("/explain")
async def explain(request: ExplainRequest):
    """Endpoint riêng cho giải thích"""
    result = handle_explain(request.topic, request.level)
    return {"topic": request.topic, "explanation": result}

@app.post("/quiz")
async def quiz(request: QuizRequest):
    """Endpoint riêng cho trắc nghiệm"""
    result = handle_quiz(request.topic, request.num_questions)
    return {"topic": request.topic, "quiz": result}

@app.post("/learning-path")
async def learning_path(request: PathRequest):
    """Endpoint riêng cho lộ trình"""
    result = handle_path(request.goal, request.days)
    return {"goal": request.goal, "roadmap": result}

@app.get("/history/{session_id}")
async def get_history(session_id: str, limit: int = 20):
    """Lấy lịch sử chat"""
    history = memory.get_history(session_id, limit)
    return {"session_id": session_id, "history": history}