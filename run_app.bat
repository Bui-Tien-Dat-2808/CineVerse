@echo off
echo Starting CineVerse Movie Reservation System...
echo ==============================================
echo 1. Running Database Migrations & Starting Backend Server (FastAPI) on http://localhost:8000 ...
start "CineVerse Backend" cmd /k "cd /d %~dp0backend && venv\Scripts\activate && alembic upgrade head && python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

echo 2. Starting Frontend Dev Server (Vite React) on http://localhost:8443 ...
start "CineVerse Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

echo ==============================================
echo Done! Systems started. Access website at: http://localhost:8443
