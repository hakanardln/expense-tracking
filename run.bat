@echo off
REM Expense Tracking Application Launcher for Windows
REM Double-click this file to run the application

echo ======================================
echo  Expense Tracking Application
echo ======================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.8 or higher from https://www.python.org
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Check if MySQL is running
echo Checking MySQL connection...
python -c "import mysql.connector; mysql.connector.connect(host='localhost', user='root', password='')" >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] MySQL is not running or cannot connect!
    echo Please start XAMPP/MySQL first.
    echo.
    pause
)

REM Check if dependencies are installed
echo Checking dependencies...
python -c "import mysql.connector" >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] Installing dependencies...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install dependencies!
        pause
        exit /b 1
    )
) else (
    echo [OK] All dependencies are installed
)

echo.
echo Starting Expense Tracking Application...
echo.

REM Run the application
python main.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Application exited with error code %errorlevel%
    pause
)

exit /b 0