@echo off
echo Yahoo Account Creator
echo ====================
echo.
python main.py
if %errorlevel% neq 0 (
    echo.
    echo Error: Failed to run the application.
    echo Make sure Python is installed and added to your PATH.
    echo You can download Python from https://www.python.org/downloads/
    echo.
    pause
)