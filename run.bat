@echo off
REM Google Meet Decision Engine - Quick Start Script

echo.
echo ========================================
echo  Google Meet Decision Engine
echo  Quick Start
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

REM Check if requirements are installed
echo.
echo [1/3] Checking dependencies...
pip show fastapi >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Error installing dependencies
        pause
        exit /b 1
    )
)
echo ✓ Dependencies OK

REM Create uploads folder
if not exist "uploads" (
    mkdir uploads
    echo ✓ Created uploads folder
)

REM Start Backend
echo.
echo [2/3] Starting Backend (FastAPI on port 8000)...
echo.
start cmd /k "uvicorn main:app --reload"
echo.

REM Wait a bit for backend to start
timeout /t 3 /nobreak

REM Start Frontend
echo.
echo [3/3] Starting Frontend (Streamlit on port 8501)...
echo.
streamlit run streamlit_app.py

pause
