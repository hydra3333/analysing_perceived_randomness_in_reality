@echo off
setlocal DisableDelayedExpansion
set "ROOT=%~dp0"
set "PY=C:\Python315\python.exe"
set "TOOL=%ROOT%tool.py"
set "CLOCK=%ROOT%clock.py"
set "BEGAN="
if exist "%CLOCK%" for /f "delims=" %%T in ('""%PY%" -I -B "%CLOCK%" NOW"') do set "BEGAN=%%T"
if defined BEGAN echo %~n0 - Started %BEGAN%. 1>&2
"%PY%" -I -B -u "%TOOL%" reports %*
set "CODE=%ERRORLEVEL%"
if defined BEGAN "%PY%" -I -B "%CLOCK%" SINCE "%BEGAN%" 1>&2
exit /b %CODE%
