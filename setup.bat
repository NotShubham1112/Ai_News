@echo off
REM Cosmic CoWork AI - Windows Setup Script
REM Run this script to install dependencies and set up the project

echo.
echo 🌌 Cosmic CoWork AI - Windows Setup
echo ====================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.10 or higher
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

REM Install requirements
echo 📚 Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ✅ Setup completed successfully!
echo.
echo Next steps:
echo 1. Configure your topic in config.json
echo 2. Set up your local LLM server (optional)
echo 3. Run the CLI: python cosmic_cli.py
echo 4. Or run pipeline: python run.py
echo.
pause
