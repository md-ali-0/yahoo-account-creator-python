@echo off
echo Yahoo Account Creator - Build Script
echo ==================================
echo.

call .venv\Scripts\activate
python build.py

echo.
echo Press any key to exit...
pause >nul