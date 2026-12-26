@echo off
echo ==================================================
echo   Starting Sales Analytics Dashboard Platform
echo ==================================================
echo.

echo [1/2] Starting Backend Server (FastAPI)...
start "Backend Server" cmd /k "cd backend && call .venv\Scripts\activate.bat && python -m uvicorn main:app --reload --port 8000"

echo [2/2] Starting Frontend App (React)...
start "Frontend React App" cmd /k "cd frontend && npm start"

echo.
echo Both services are booting up in separate windows.
echo The frontend will automatically open in your default browser at http://localhost:3000
echo.
echo You can safely close this window.
pause
