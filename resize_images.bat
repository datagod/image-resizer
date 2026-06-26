@echo off
setlocal

if "%~1"=="" (
    echo Usage: drag a folder onto this file, or run:
    echo   resize_images.bat "C:\path\to\images"
    echo.
    pause
    exit /b 1
)

set "SCRIPT_DIR=%~dp0"
python "%SCRIPT_DIR%resize_images.py" "%~1"
echo.
pause