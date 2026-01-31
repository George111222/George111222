@echo off
chcp 65001 >nul
echo 🏇 内蒙古形象研究数据采集工具
echo ================================

REM 检查Python环境
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到Python，请先安装Python
    pause
    exit /b 1
)

REM 切换到脚本所在目录
cd /d "%~dp0"

REM 检查是否安装了streamlit
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo 📦 正在安装依赖...
    pip install -r requirements.txt
)

echo 🚀 启动应用...
echo 📍 访问地址: http://localhost:8501
echo.

streamlit run app.py
pause
