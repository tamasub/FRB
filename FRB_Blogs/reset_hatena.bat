@echo off
setlocal
chcp 65001 >nul
where py >nul 2>&1
if errorlevel 1 goto use_python
py -3 "%~dp0scripts\article_sync.py" --mode reset-hatena
exit /b %errorlevel%
:use_python
python "%~dp0scripts\article_sync.py" --mode reset-hatena
exit /b %errorlevel%
