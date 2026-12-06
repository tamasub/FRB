@echo off
setlocal
chcp 65001 >nul
where py >nul 2>&1
if errorlevel 1 goto use_python
py -3 "%~dp0FRB_Blogs\scripts\make_chat_zip.py" %*
set "RC=%errorlevel%"
goto finish
:use_python
python "%~dp0FRB_Blogs\scripts\make_chat_zip.py" %*
set "RC=%errorlevel%"
:finish
if not "%RC%"=="0" echo ZIP creation failed.
pause
exit /b %RC%
