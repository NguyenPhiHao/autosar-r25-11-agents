@echo off
cd /d "%~dp0.."
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8765 ^| findstr LISTENING') do taskkill /F /PID %%a >nul 2>&1
if not exist "env\.venv\Scripts\python.exe" (
    echo [ERROR] Khong tim thay env\.venv
    pause
    exit /b 1
)
echo Dang khoi dong AUTOSAR R25-11 V-Model Studio v3...
env\.venv\Scripts\python.exe UI\web_ui.py
pause
