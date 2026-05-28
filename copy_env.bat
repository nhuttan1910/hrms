@echo off
set SOURCE=.env
set TARGET_ROOT=services

echo Copying %SOURCE% to all subfolders in %TARGET_ROOT% (excluding nodejs-socket) ...

for /d %%i in (%TARGET_ROOT%\*) do (
    if /I not "%%~nxi"=="nodejs-socket" (
        copy /Y "%SOURCE%" "%%i\.env" >nul
        echo Copied .env to %%i
    ) else (
        echo Skipped %%i
    )
)

echo Done!
pause
