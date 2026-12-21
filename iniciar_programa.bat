@echo off
cd /d "%~dp0programa"

where py >nul 2>nul
if %errorlevel%==0 (
    py -3 programa.py
) else (
    python programa.py
)

pause
