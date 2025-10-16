@echo off
REM ========================================
REM 初始化 Git 倉庫
REM ========================================
git init

REM ========================================
REM 設定 Git 使用者資訊（請自行修改）
REM 若已設定過可跳過，這邊會每次都設定
REM ========================================
git config user.name "notpoyuan"
git config user.email "awayschool@gmail.com"

REM ========================================
REM 建立 README.md（可選）
REM 如果已存在就略過
REM ========================================
IF NOT EXIST README.md (
    echo # boshuo-use-python-data-20251016 > README.md
)

REM ========================================
REM 新增所有檔案到 Git 暫存區
REM ========================================
git add .

REM ========================================
REM 提交第一次版本
REM ========================================
git commit -m "Initial commit: 建立資料夾與 README"

REM ========================================
REM 設定 main 為主分支（避免錯誤）
REM ========================================
git branch -M main

REM ========================================
REM 設定遠端 GitHub 倉庫
REM 如果已設定過，會出錯，所以用條件判斷略過
REM ========================================
git remote get-url origin >nul 2>&1
IF ERRORLEVEL 1 (
    git remote add origin https://github.com/notpoyuan/boshuo-use-python-data-20251016.git
) ELSE (
    echo 已設定過 origin 遠端，略過新增。
)

REM ========================================
REM 推送到 GitHub 主分支 (main)
REM ========================================
git push -u origin main

REM ========================================
REM 暫停畫面，讓使用者看到結果
REM ========================================
pause
