@echo off
setlocal
cd /d "%~dp0"

if not exist "%~dp0programa.py" (
    echo Erro: programa.py nao foi encontrado em "%~dp0".
    echo Extraia o projeto completo para uma pasta permanente e execute este arquivo novamente.
    pause
    exit /b 1
)

where py >nul 2>nul
if %errorlevel%==0 (
    py -3 "%~dp0programa.py"
) else (
    python "%~dp0programa.py"
)

pause
