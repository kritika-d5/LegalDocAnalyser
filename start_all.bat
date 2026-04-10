@echo off
setlocal EnableExtensions

REM Start everything for LegalDocsAnalyser on Windows.
REM - Backend: FastAPI (Uvicorn) on http://127.0.0.1:8000
REM - Frontend: static server for /frontend on http://127.0.0.1:5173

cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
  echo [ERROR] venv not found at "%CD%\venv".
  echo         Create it first: python -m venv venv ^&^& venv\Scripts\pip install -r requirements.txt
  exit /b 1
)

REM Ensure `import src....` works when running from repo root.
set "PYTHONPATH=%CD%"

echo [INFO] Starting backend (FastAPI)...
start "LegalDocsAnalyser API" "%CD%\venv\Scripts\python.exe" -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000

echo [INFO] Starting frontend static server...
start "LegalDocsAnalyser Frontend" /d "%CD%\frontend" "%CD%\venv\Scripts\python.exe" -m http.server 5173 --bind 127.0.0.1

REM Give servers a moment to start, then open the UI.
ping 127.0.0.1 -n 3 >nul
start "" "http://127.0.0.1:5173"

echo [OK] Launched. Close the two windows to stop.
endlocal

