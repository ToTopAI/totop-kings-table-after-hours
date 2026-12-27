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
start "The Last Turn" /D "%SCENE%" "%GODOT%" --path "%SCENE%" --windowed --resolution 1280x720 --max-fps 30 --log-file "%WORK%\free-walk.log" -- explore glass=.54 msaa=1
exit /b
:extract
echo Open FreeWalk.cmd in the original play folder.
pause
exit /b 1
