@echo off
cd /d "%~dp0android"
call gradle assembleDebug
if errorlevel 1 exit /b 1
copy /Y app\build\outputs\apk\debug\app-debug.apk ..\DirectPlay.apk
