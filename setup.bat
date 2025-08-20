@echo off
echo 🏨 Setting up Hotel Data Analysis Environment
echo =============================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)

echo ✅ Python found: 
python --version

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv hotel_analysis_env

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call hotel_analysis_env\Scripts\activate.bat

REM Upgrade pip
echo ⬆️ Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo 📚 Installing dependencies...
pip install -r requirements.txt

echo.
echo ✅ Setup completed successfully!
echo.
echo 🚀 To get started:
echo 1. Activate the environment: hotel_analysis_env\Scripts\activate.bat
echo 2. Run the analysis: python main.py
echo.
echo 🔧 To deactivate: deactivate
echo.
echo Happy analyzing! 🏨📊✨
pause
