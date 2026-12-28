@echo off
cd /d "%~dp0"
if not exist "env\.venv\Scripts\python.exe" (
    echo [ERROR] Khong tim thay moi truong ao env\.venv
    pause
    exit /b 1
)
echo Dang khoi dong AUTOSAR R25-11 Multi-Agent Web UI...
env\.venv\Scripts\python.exe agents\src-agents\web_ui.py
pause
