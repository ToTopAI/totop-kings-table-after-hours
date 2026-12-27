@echo off
setlocal EnableExtensions
cd /d "%~dp0" || exit /b 1
set "ROOT=%~dp0"
set "SCENE=%ROOT%source"
set "GODOT=%ROOT%engine\Godot_v4.7.1-stable_win64.exe"
set "WORK=%ROOT%runtime"
if not exist "%SCENE%\project.godot" goto :extract
if not exist "%GODOT%" goto :extract
if not exist "%WORK%" mkdir "%WORK%"
set "TEMP=%WORK%\Temp"
set "TMP=%TEMP%"
set "TMPDIR=%TEMP%"
set "HOME=%WORK%\home"
set "USERPROFILE=%HOME%"
set "APPDATA=%WORK%\AppData\Roaming"
set "LOCALAPPDATA=%WORK%\AppData\Local"
set "CUDA_CACHE_PATH=%WORK%\cuda"
set "__GL_SHADER_DISK_CACHE_PATH=%WORK%\gl"
set "XDG_CACHE_HOME=%WORK%\cache"
for %%G in ("%TEMP%" "%HOME%" "%APPDATA%" "%LOCALAPPDATA%" "%CUDA_CACHE_PATH%" "%__GL_SHADER_DISK_CACHE_PATH%" "%XDG_CACHE_HOME%") do if not exist "%%~G" mkdir "%%~G"
if /I "%~1"=="check" goto :check
if /I "%~1"=="lite" goto :lite
if /I "%~1"=="cinema" goto :cinema
if /I "%~1"=="cinecheck" goto :cinecheck
start "The Last Turn" /D "%SCENE%" "%GODOT%" --path "%SCENE%" --log-file "%WORK%\the-last-turn.log" -- auto
exit /b
:lite
start "The Last Turn" /D "%SCENE%" "%GODOT%" --path "%SCENE%" --log-file "%WORK%\the-last-turn.log" --resolution 1280x720 -- auto dry glass=.51 msaa=1
exit /b
:cinema
start "The Last Turn" /D "%SCENE%" "%GODOT%" --path "%SCENE%" --log-file "%WORK%\cinema.log" -- cinema lens=.83
exit /b
:cinecheck
start "" /b /wait /D "%SCENE%" "%GODOT%" --headless --disable-render-loop --fixed-fps 60 --audio-driver Dummy --quit-after 2980 --path "%SCENE%" --log-file "%WORK%\cinemacheck.log" -- cinemacheck lens=.83
exit /b %errorlevel%
:check
start "" /b /wait /D "%SCENE%" "%GODOT%" --headless --disable-render-loop --fixed-fps 60 --audio-driver Dummy --quit-after 3060 --path "%SCENE%" --log-file "%WORK%\walktest.log" -- verify
exit /b %errorlevel%
:extract
echo Extract the entire The Last Turn folder before running Play.cmd.
pause
exit /b 1
