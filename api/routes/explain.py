# api/routes/explain.py
from shared.llm import call_llm

def handle_explain(topic: str, level: str = "dễ hiểu") -> str:
    """Xử lý yêu cầu giải thích - phiên bản đơn giản"""
    
    prompt = f"""Bạn là gia sư AI. Hãy giải thích chủ đề "{topic}" cho học sinh.
    
Phong cách: {level}
Yêu cầu:
- Dễ hiểu
- Có ví dụ thực tế
- Kết luận ngắn gọn

Trả lời bằng tiếng Việt."""
    
    return call_llm(prompt)