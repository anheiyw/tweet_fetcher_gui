@echo off
chcp 65001 >nul
echo ========================================
echo 推文抓取工具 - 打包脚本
echo Tweet Fetcher - Build Script
echo ========================================
echo.

echo 检查 PyInstaller...
python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo 正在安装 PyInstaller...
    python -m pip install pyinstaller
) else (
    echo PyInstaller 已安装
)
echo.

echo 开始打包...
python -m PyInstaller --onefile --windowed --name "推文抓取工具" --icon=NONE tweet_fetcher_gui.py

echo.
echo ========================================
if exist "dist\推文抓取工具.exe" (
    echo 打包成功！
    echo 可执行文件位置: dist\推文抓取工具.exe
) else (
    echo 打包失败，请检查错误信息
)
echo ========================================
echo.

pause