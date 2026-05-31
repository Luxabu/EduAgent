# shared/llm.py
import ollama
from .config import Config

def call_llm(prompt: str) -> str:
    """Gọi LLM (Qwen3.6) - phiên bản đơn giản, không tool"""
    try:
        response = ollama.generate(
            model=Config.MODEL_NAME,
            prompt=prompt,
            options={
                "temperature": 0.7,
                "num_predict": 2048
            }
        )
        return response['response']
    except Exception as e:
        return f"❌ Lỗi gọi LLM: {str(e)}"

def call_llm_with_image(prompt: str, image_bytes: bytes) -> str:
    """Gọi LLM với ảnh (dùng MiniCPM-V nếu có) - tạm thời bỏ qua"""
    # TODO: Sẽ implement sau
    return "⚠️ Tính năng đọc ảnh đang phát triển"