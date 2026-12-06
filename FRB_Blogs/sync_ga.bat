@echo off
setlocal
chcp 65001 >nul
python "%~dp0scripts\ga_sync.py" %*
exit /b %errorlevel%
