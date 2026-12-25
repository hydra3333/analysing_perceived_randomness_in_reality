@echo off
set COMPUTERNAME=WINE
set X=D:\DELETE_ME\S6R1
cd /d "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB"
mkdir %X%
echo ==== 1. a new folder for each game
call DB_PYTHON.bat D:\r052_trial.py POWERBALL %X%\R052_STAGE_6_POWERBALL
echo CODE %ERRORLEVEL%
call DB_PYTHON.bat D:\r052_trial.py OZLOTTO %X%\R052_STAGE_6_OZLOTTO
echo CODE %ERRORLEVEL%
echo ==== 2. the same folder again
call DB_PYTHON.bat D:\r052_trial.py POWERBALL %X%\R052_STAGE_6_POWERBALL
echo CODE %ERRORLEVEL%
echo ==== 3. a folder that a stopped run left, with an old copy and an old note in it
mkdir %X%\LEFT
echo old> %X%\LEFT\work_POWERBALL.sqlite
echo old> %X%\LEFT\first_build_POWERBALL.txt
call DB_PYTHON.bat D:\r052_trial.py POWERBALL %X%\LEFT
echo CODE %ERRORLEVEL%
dir /b %X%\LEFT
echo ==== 4. an empty folder that is there already
mkdir %X%\EMPTY
call DB_PYTHON.bat D:\r052_trial.py POWERBALL %X%\EMPTY
echo CODE %ERRORLEVEL%
echo ==== 5. a folder inside the tree
call DB_PYTHON.bat D:\r052_trial.py POWERBALL "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\NEW"
echo CODE %ERRORLEVEL%
if exist NEW echo WRITTEN IN THE TREE
echo ==== 6. the folder above it is not there
call DB_PYTHON.bat D:\r052_trial.py POWERBALL %X%\NOT_THERE\NEW
echo CODE %ERRORLEVEL%
if exist %X%\NOT_THERE echo MADE
echo ==== 7. planted: too little RAM for the database
call DB_PYTHON.bat D:\planted.py RAM POWERBALL %X%\RAM
echo CODE %ERRORLEVEL%
echo ==== 8. planted: the copy fails
call DB_PYTHON.bat D:\planted.py COPY POWERBALL %X%\COPY
echo CODE %ERRORLEVEL%
