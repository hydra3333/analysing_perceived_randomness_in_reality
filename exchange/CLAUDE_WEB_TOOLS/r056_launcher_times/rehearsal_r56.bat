@echo off
cd /d "D:\DELETE_ME\r 56\t_DEV"
call Who_Uses.bat rankings_v1.py > "..\out\who.txt"
echo == code %ERRORLEVEL%
call Run_Reports.bat > "..\out\reports.txt"
echo == code %ERRORLEVEL%
call Run_Studies.bat > "..\out\studies.txt"
echo == code %ERRORLEVEL%
call Backup.bat > "..\out\backup.txt"
echo == code %ERRORLEVEL%
call Retire_Method.bat E_999/NONE > "..\out\retire.txt"
echo == code %ERRORLEVEL%
call Run_Research.bat --no-update > "..\out\research.txt"
echo == code %ERRORLEVEL%
ren DB\system\db_times.py gone.py
call Who_Uses.bat rankings_v1.py > "..\out\who2.txt"
echo == code %ERRORLEVEL%, without db_times.py
ren DB\system\gone.py db_times.py
