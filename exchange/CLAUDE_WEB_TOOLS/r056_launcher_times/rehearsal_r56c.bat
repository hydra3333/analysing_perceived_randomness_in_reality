@echo off
cd /d "D:\DELETE_ME\r 56\rel\RELEASE_VM_20261226_033734"
call Install_Release.bat --check > ..\..\out\check.txt
echo == code %ERRORLEVEL%
call Install_Release.bat > ..\..\out\refused.txt
echo == code %ERRORLEVEL%
call Copy_From_Backup.bat > ..\..\out\copy.txt
echo == code %ERRORLEVEL%
