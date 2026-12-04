@echo off
echo Attempting to deactivate Python Virtual environment ...
call "%~dp0.venv\Scripts\deactivate.bat"
if defined VIRTUAL_ENV (
    echo Python Virtual environment is still active.
) else (
    echo Python Virtual environment is not active.
)
exit /b
