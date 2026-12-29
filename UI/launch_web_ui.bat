@echo off
chcp 65001 >nul
cd /d "%~dp0.."

echo [UI] Checking port 8765...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8765 ^| findstr LISTENING') do (
    echo [UI] Stopping old process PID %%a on port 8765...
    taskkill /F /PID %%a >nul 2>&1
)

if exist "env\.venv\Scripts\activate.bat" (
    call "env\.venv\Scripts\activate.bat"
) else (
    echo [WARN] env\.venv not found. Using system Python.
)

echo [UI] Starting AUTOSAR R25-11 V-Model Studio v6.2 (Light Edition)...
python "UI\web_ui.py"
pause
