@echo off
chcp 65001 >nul
cd /d "%~dp0"

where py >nul 2>nul
if not errorlevel 1 (
    py -3 tic_tac_toe.py
) else (
    python tic_tac_toe.py
)

if errorlevel 1 pause
