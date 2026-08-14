@echo off
rem Portable AI Workspace - init (delegates to PowerShell)
rem Kept ASCII-only on purpose: avoids codepage issues on any Windows locale.
rem All logic lives in init.ps1; this bat only launches it safely.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0init.ps1"
if errorlevel 1 (
  echo Init failed. See the message above.
)
pause
