@echo off
echo MindLens Setup Script
echo ====================

echo.
echo This script will set up the MindLens environment and install dependencies.
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

echo Python found. Starting setup...
echo.

REM Run the setup script
python setup.py

if errorlevel 1 (
    echo.
    echo Setup failed. Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo Setup completed successfully!
echo.
echo You can now run the application using:
echo   python main.py          (Command line interface)
echo   streamlit run app.py    (Web interface)
echo.
pause

