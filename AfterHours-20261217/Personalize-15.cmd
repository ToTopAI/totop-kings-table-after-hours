@echo off
setlocal
cd /d "%~dp0"
powershell.exe -NoProfile -File "%~dp0Personalize-15.ps1"
pause
