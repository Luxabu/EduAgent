@echo off
title EduMate - AI Learning Assistant
echo ========================================
echo   EduMate - AI Learning Assistant
echo   Starting Backend + Frontend
echo ========================================
echo.

:: Kích hoạt môi trường ảo
if defined VIRTUAL_ENV (
    echo [OK] Already in virtual environment: %VIRTUAL_ENV%
) else (
    echo [!] Not in virtual environment. Activating...
    if not exist "venv\Scripts\activate.bat" (
        echo [!] Virtual environment not found! Creating...
        python -m venv venv
    )
    call venv\Scripts\activate.bat
    echo [OK] Virtual environment activated
)
echo.



:: Chạy FastAPI backend (trong terminal mới)
echo [1/4] Starting FastAPI Backend...
start "EduMate Backend" cmd /k "cd /d %~dp0 && call venv\Scripts\activate && cd api && python run.py"

:: Đợi backend khởi động (5 giây)
echo [2/4] Waiting for backend to start (5 seconds)...
timeout /t 2 /nobreak > nul

:: Chạy Streamlit frontend (trong terminal mới)
echo [3/4] Starting Streamlit Frontend...
start "EduMate Frontend" cmd /k "cd /d %~dp0 && call venv\Scripts\activate && streamlit run frontend/app.py --server.port 8501"

echo.
echo ========================================
echo   All services started!
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:8501
echo ========================================
echo.
echo [INFO] Close the terminal windows to stop services.
echo.

pause