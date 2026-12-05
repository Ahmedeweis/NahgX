@echo off
title NahgX - Dev Server
cd /d "%~dp0"

where npm >nul 2>nul
if errorlevel 1 (
  echo [X] Node.js / npm is not installed. Install it from https://nodejs.org
  pause
  exit /b 1
)

if not exist "node_modules" (
  echo Installing packages...
  call npm install
  if errorlevel 1 (
    echo [X] npm install failed.
    pause
    exit /b 1
  )
)

echo Starting NahgX on http://localhost:5173 ...
call npm run dev -- --open

pause
