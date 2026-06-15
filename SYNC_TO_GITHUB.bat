@echo off
setlocal
cd /d "%~dp0"

if "%GITHUB_REPO%"=="" set GITHUB_REPO=ahmedlabib33-boop/leila_creative_learning_studio
if "%GITHUB_BRANCH%"=="" set GITHUB_BRANCH=main

if "%GITHUB_TOKEN%"=="" (
    echo Missing GITHUB_TOKEN.
    echo.
    echo Create a GitHub Personal Access Token with repository contents permission.
    echo Then run this in PowerShell:
    echo.
    echo   $env:GITHUB_TOKEN="YOUR_TOKEN_HERE"
    echo   .\SYNC_TO_GITHUB.bat
    echo.
    pause
    exit /b 1
)

python scripts\github_api_sync.py --repo "%GITHUB_REPO%" --branch "%GITHUB_BRANCH%"
pause
