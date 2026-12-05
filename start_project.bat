
@echo off
title AI Voice Agent Safety Monitoring
cd /d "%~dp0"

echo [1/4] Creating project environment if required...
if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
    if errorlevel 1 (
        echo Failed to create virtual environment.
        pause
        exit /b 1
    )
)

echo [2/4] Installing pinned dependencies...
".venv\Scripts\python.exe" -m pip install -r requirements-lock.txt
if errorlevel 1 (
    echo Dependency installation failed.
    pause
    exit /b 1
)

echo [3/4] Starting FastAPI server...
start "Voice Safety API" cmd /k ""%CD%\.venv\Scripts\python.exe" -m uvicorn api:app --host 127.0.0.1 --port 8000"

echo Waiting for API...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ready = $false; for ($i = 0; $i -lt 30; $i++) { try { $r = Invoke-WebRequest -Uri 'http://127.0.0.1:8000/health' -UseBasicParsing -TimeoutSec 2; if ($r.StatusCode -eq 200) { $ready = $true; break } } catch {}; Start-Sleep -Seconds 1 }; if (-not $ready) { exit 1 }"

if errorlevel 1 (
    echo API failed to start. Check the API window.
    pause
    exit /b 1
)

echo [4/4] Starting Streamlit dashboard...
start "Voice Safety Dashboard" cmd /k ""%CD%\.venv\Scripts\python.exe" -m streamlit run app.py"

timeout /t 3 /nobreak >nul
start "" "http://localhost:8501"

echo Both services have been started.
