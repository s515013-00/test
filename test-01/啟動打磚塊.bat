@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if %errorlevel%==0 (
    set "PYTHON=py"
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        set "PYTHON=python"
    ) else (
        echo 找不到 Python，請先安裝 Python 3。
        pause
        exit /b 1
    )
)

%PYTHON% -c "import pygame" >nul 2>nul
if errorlevel 1 (
    echo 正在安裝遊戲需要的套件 pygame...
    %PYTHON% -m pip install -r requirements.txt
    if errorlevel 1 (
        echo 安裝失敗，請確認網路連線與 Python pip 設定。
        pause
        exit /b 1
    )
)

%PYTHON% main.py
if errorlevel 1 pause
