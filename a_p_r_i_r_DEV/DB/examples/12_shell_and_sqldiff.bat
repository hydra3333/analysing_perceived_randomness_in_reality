@echo off
setlocal DisableDelayedExpansion
rem A worked example of R-052: the two shipped SQLite programs called directly.
rem Usage, from the DB folder:   examples\12_shell_and_sqldiff.bat first.sqlite second.sqlite
rem sqldiff compares two databases, or one table of two (--table my_table), and prints what would make the first the
rem same as the second. The shell answers one question and ends. Neither changes a file here: sqldiff only reads,
rem and the shell is told -readonly. DB_OPEN.bat is the everyday way into the shell.
set "TOOLS=%~dp0..\system\tools"
if not exist "%TOOLS%\sqldiff.exe" goto :missing
if not exist "%~1" goto :usage
if not exist "%~2" goto :usage
echo How many rows differ, table by table (sqldiff --summary):
"%TOOLS%\sqldiff.exe" --summary "%~1" "%~2"
echo.
echo What built each (the shell, one question, then it ends):
"%TOOLS%\sqlite3.exe" -readonly -box "%~1" "SELECT bld_gam_id, bld_last_drw_number, bld_stamp FROM build"
"%TOOLS%\sqlite3.exe" -readonly -box "%~2" "SELECT bld_gam_id, bld_last_drw_number, bld_stamp FROM build"
exit /b %ERRORLEVEL%
:usage
echo Give two database files that are there: examples\12_shell_and_sqldiff.bat first.sqlite second.sqlite
exit /b 2
:missing
echo The SQLite programs are not in DB\system\tools. In a QA or a PROD: install a release that carries DB.
exit /b 2
