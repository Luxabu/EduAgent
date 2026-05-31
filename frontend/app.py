# frontend/app.py
import streamlit as st
import requests
import uuid

# ========== CẤU HÌNH ==========
API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="EduAgent - AI Learning Assistant",
    page_icon="📚",
    layout="wide"
)

# Khởi tạo session
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

# ========== GỌI API ==========
def call_api(message: str) -> tuple:
    """Gọi FastAPI backend"""
    try:
        response = requests.post(
            f"{API_URL}/chat",
            json={
                "message": message,
                "session_id": st.session_state.session_id
            },
            timeout=120
        )
        if response.status_code == 200:
            data = response.json()
            return data["reply"], data["intent"]
        else:
            return f"❌ Lỗi API: {response.status_code}", "error"
    except requests.exceptions.ConnectionError:
        return "❌ Không kết nối được backend. Đã chạy FastAPI chưa?", "error"
    except Exception as e:
        return f"❌ Lỗi: {str(e)}", "error"

# ========== GIAO DIỆN ==========
st.title("📚 EduAgent - AI Learning Assistant")

# Sidebar
with st.sidebar:
    st.markdown("### 🔧 Trạng thái")
    
    # Kiểm tra kết nối backend
    try:
        health = requests.get(f"{API_URL}/health", timeout=300)
        if health.status_code == 200:
            st.success("✅ Backend đã kết nối")
        else:
            st.error("❌ Backend lỗi")
    except:
        st.error("❌ Backend không chạy. Chạy lệnh: python api/run.py")
    
    st.markdown("---")
    st.markdown(f"**Session ID:** {st.session_state.session_id[:8]}...")
    
    if st.button("🗑️ Xóa lịch sử"):
        st.session_state.messages = []
        st.rerun()

# Hiển thị lịch sử chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg["role"] == "assistant" and "intent" in msg:
            st.caption(f"🔍 {msg['intent']}")

# Input chat
if prompt := st.chat_input("Nhập câu hỏi của bạn..."):
    # Hiển thị user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    
    # Gọi API
    with st.chat_message("assistant"):
        with st.spinner("Đang suy nghĩ..."):
            reply, intent = call_api(prompt)
            st.write(reply)
            st.caption(f"🔍 {intent}")
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply,
        "intent": intent
    })