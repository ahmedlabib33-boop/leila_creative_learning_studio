@echo off
setlocal
cd /d "%~dp0"

git status --short
git add -A
git diff --cached --quiet
if %errorlevel%==0 (
    echo No changes to commit.
    pause
    exit /b 0
)

for /f "tokens=1-4 delims=/.: " %%a in ("%date% %time%") do set STAMP=%%a-%%b-%%c-%%d
git commit -m "Auto sync Leila Creative Learning Studio"
git push -u origin main
pause
