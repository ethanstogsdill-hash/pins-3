@echo off
REM Quick start script for Pinterest Analytics Dashboard (Windows)

echo Starting Pinterest Analytics Dashboard...
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if dependencies are installed
if not exist "venv\installed" (
    echo Installing dependencies...
    pip install -r requirements.txt
    type nul > venv\installed
    echo Dependencies installed
)

REM Check if .env exists
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo .env file created (Demo Mode enabled by default)
)

REM Create exports directory if it doesn't exist
if not exist "exports\" mkdir exports

echo.
echo Starting dashboard...
echo URL: http://localhost:8501
echo Demo Mode: Check the dashboard sidebar to switch modes
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run Streamlit
streamlit run app.py
