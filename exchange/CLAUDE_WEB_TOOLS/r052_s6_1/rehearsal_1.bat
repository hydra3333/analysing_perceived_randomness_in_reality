@echo off
set COMPUTERNAME=WINE
cd /d "D:\DELETE_ME\full\full_DEV\DB"
echo ==== 1. DB_BUILD with the ranking files of 100 draws moved aside
call DB_BUILD.bat OZLOTTO
echo CODE %ERRORLEVEL%
echo ==== 2. an opening of that database
call DB_QUERY.bat OZLOTTO examples\02_draws_in_common.sql
echo CODE %ERRORLEVEL%
echo ==== 3. what the box says to do
cd /d "D:\DELETE_ME\full\full_DEV"
call Run_Reports.bat --game OZLOTTO
echo CODE %ERRORLEVEL%
cd /d "D:\DELETE_ME\full\full_DEV\DB"
call DB_BUILD.bat OZLOTTO
echo CODE %ERRORLEVEL%
echo ==== 4. an opening of the new database
call DB_QUERY.bat OZLOTTO examples\02_draws_in_common.sql
echo CODE %ERRORLEVEL%
