# api/routes/path.py
from shared.llm import call_llm

def handle_path(goal: str, days: int = 7) -> str:
    """Xử lý yêu cầu lộ trình học"""
    
    prompt = f"""Lập lộ trình học "{goal}" trong {days} ngày.

Mỗi ngày:
- Chủ đề
- Thời lượng
- Bài tập nhỏ

Định dạng markdown, dễ đọc."""
    
    return call_llm(prompt)