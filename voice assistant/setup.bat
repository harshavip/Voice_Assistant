@echo off
cd /d "%~dp0"

echo =====================================
echo     PROJECT SETUP STARTED
echo =====================================

if exist "requirements.txt" (
    echo Installing Python modules...
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
) else (
    echo ERROR: requirements.txt not found.
)

echo.
echo Setup completed.
pause