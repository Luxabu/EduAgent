# api/routes/quiz.py
from shared.llm import call_llm

def handle_quiz(topic: str, num_questions: int = 3) -> str:
    """Xử lý yêu cầu sinh câu hỏi trắc nghiệm - bản đơn giản"""
    
    prompt = f"""Hãy sinh {num_questions} câu hỏi trắc nghiệm về "{topic}".

Mỗi câu có dạng:
Câu 1: [nội dung]
A. ...
B. ...
C. ...
D. ...
Đáp án: X

Trả lời bằng tiếng Việt."""
    
    return call_llm(prompt)