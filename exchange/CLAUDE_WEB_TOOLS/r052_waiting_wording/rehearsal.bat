@echo off
set COMPUTERNAME=WINE
cd /d "D:\DELETE_ME\full\full_DEV\DB"
echo ==== 1. an older database with the reports of 100 draws missing; the second statement fails
call DB_QUERY.bat DB_OZLOTTO_d1604_20261225_101237767.sqlite D:\DELETE_ME\tm\bad.sql
echo ==== 2. a build with the new words
call DB_BUILD.bat OZLOTTO
