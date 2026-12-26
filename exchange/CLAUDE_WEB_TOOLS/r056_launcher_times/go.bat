@echo off
call "%~dp0T.bat" 3 "a b"
echo CODE %ERRORLEVEL%
ren "%~dp0clock.py" gone.py
call "%~dp0T.bat" 0
echo CODE %ERRORLEVEL%
ren "%~dp0gone.py" clock.py
