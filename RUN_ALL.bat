@echo off
echo Starting Fraud Detection System...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start FastAPI backend
start "API Server" cmd /k "uvicorn api.app:app --reload --port 8000"

REM Give API a moment to start
timeout /t 2 >nul

REM Start Simulator
start "Simulator" cmd /k "python simulator\simulator.py"

REM Give simulator a moment to start
timeout /t 1 >nul

REM Start Dashboard
start "Dashboard" cmd /k "streamlit run dashboard/dashboard.py"

echo All services launched.
pause
