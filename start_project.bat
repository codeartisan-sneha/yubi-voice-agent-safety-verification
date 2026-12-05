
@echo off
title AI Voice Agent Safety Monitoring

echo Starting FastAPI server...
start "Voice Safety API" cmd /k "python -m uvicorn api:app --host 127.0.0.1 --port 8000"

echo Waiting for API to become ready...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ready = $false; for ($i = 0; $i -lt 30; $i++) { try { $r = Invoke-WebRequest -Uri 'http://127.0.0.1:8000/health' -UseBasicParsing -TimeoutSec 2; if ($r.StatusCode -eq 200) { $ready = $true; break } } catch {}; Start-Sleep -Seconds 1 }; if (-not $ready) { exit 1 }"

if errorlevel 1 (
    echo API failed to start. Check the API window.
    pause
    exit /b 1
)

echo Starting Streamlit dashboard...
start "Voice Safety Dashboard" cmd /k "python -m streamlit run app.py"

timeout /t 3 /nobreak >nul
start "" "http://localhost:8501"

echo Both services have been started.

