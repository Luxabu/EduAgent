# Final - Project

Một project gồm backend Python và frontend. Tập trung vào API, giao diện và bài quiz.

## Nội dung
- Backend: Python (tham khảo [requirements.txt](requirements.txt))
- Frontend: mã nguồn trong thư mục [frontend/](frontend/)

## Yêu cầu
- Python 3.8+
- (Nếu frontend dùng Node) Node.js và npm/yarn

## Cài đặt
1. Tạo môi trường ảo và kích hoạt (Windows):

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Cài đặt phụ thuộc Python:

```bash
pip install -r requirements.txt
```

3. Nếu frontend cần cài Node packages (tuỳ cấu hình):

```bash
cd frontend
npm install
```

## Chạy ứng dụng

- Chạy backend (ví dụ Flask):

```bash
python frontend/app.py
```

- Hoặc chạy frontend dev server nếu có (tuỳ framework):

```bash
cd frontend
npm run dev
```

## Cấu trúc thư mục (tóm tắt)

- `api/` - mã API
- `frontend/` - giao diện, có `app.py` và `pages/`
- `quiz/` - nội dung quiz
- `shared/` - modules dùng chung
- `requirements.txt` - thư viện Python

## Ghi chú
- Không đẩy file bí mật lên git; xem `.gitignore` để biết các mục đã loại trừ.

## Liên hệ
- Nếu cần thay đổi README hoặc thêm hướng dẫn chi tiết, báo tôi biết.
