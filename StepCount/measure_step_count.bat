@echo off
setlocal
cd /d "%~dp0"
py -3 "%~dp0record_step_count.py" %*
set "RC=%ERRORLEVEL%"
echo.
pause
exit /b %RC%
