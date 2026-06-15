@echo off
setlocal
cd /d "%~dp0"

if "%GIT_SYNC_INTERVAL%"=="" set GIT_SYNC_INTERVAL=30

echo Git auto-sync is running.
echo Repository: https://github.com/ahmedlabib33-boop/leila_creative_learning_studio
echo Branch: main
echo Interval: %GIT_SYNC_INTERVAL% seconds
echo Press Ctrl+C to stop.
echo.

:loop
git status --short
git add -A
git diff --cached --quiet
if errorlevel 1 (
    git commit -m "Auto sync Leila Creative Learning Studio"
    git push -u origin main
) else (
    echo No changes detected.
)
timeout /t %GIT_SYNC_INTERVAL% /nobreak >nul
goto loop
