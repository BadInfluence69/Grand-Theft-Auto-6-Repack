@echo off
cd /d "%~dp0"

python DL.py
if errorlevel 1 (
    echo DL.py exited with an error. Skipping verification.
    pause
    exit /b 1
)

python verify_parts.py
pause