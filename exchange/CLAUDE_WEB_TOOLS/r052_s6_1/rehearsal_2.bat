@echo off
set COMPUTERNAME=WINE
cd /d "D:\DELETE_ME\full\full_DEV\DB"
echo ==== 5. an opening of the database of part 1, by its name
call DB_QUERY.bat DB_OZLOTTO_d1604_20261225_101237767.sqlite examples\02_draws_in_common.sql
echo CODE %ERRORLEVEL%
echo ==== 6. an opening of the database of part 3, by its name
call DB_QUERY.bat DB_OZLOTTO_d1604_20261225_101409579.sqlite examples\02_draws_in_common.sql
echo CODE %ERRORLEVEL%
