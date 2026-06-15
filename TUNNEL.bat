@echo off
setlocal

if "%APP_NAME%"=="" set APP_NAME=Leila Creative Learning Studio
if "%APP_HOST%"=="" set APP_HOST=127.0.0.1
if "%APP_PORT%"=="" set APP_PORT=8642
if "%CF_METRICS_URL%"=="" set CF_METRICS_URL=127.0.0.1:20262
set APP_URL=http://%APP_HOST%:%APP_PORT%

cd /d "%~dp0"

echo.
echo %APP_NAME%
echo Local app: %APP_URL%
echo.

where cloudflared >nul 2>nul
if errorlevel 1 (
    echo cloudflared was not found in PATH.
    echo Install Cloudflare Tunnel first, then run this file again.
    echo Download: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/
    pause
    exit /b 1
)

if not exist "exports\reports" mkdir "exports\reports"

echo Starting Streamlit on %APP_URL% ...
start "%APP_NAME%" cmd /k "python -m streamlit run app.py --server.port %APP_PORT% --server.address %APP_HOST% --server.headless true"

timeout /t 8 /nobreak >nul

echo.
echo Starting Cloudflare quick tunnel...
echo The public trycloudflare.com URL will appear below.
echo Logs: exports\reports\cloudflared_quick_stderr.log
echo.

cloudflared tunnel --url %APP_URL% --protocol http2 --metrics %CF_METRICS_URL% 2> "exports\reports\cloudflared_quick_stderr.log"

echo.
echo Tunnel stopped.
pause
