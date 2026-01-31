#!/bin/bash
# 内蒙古形象研究数据采集工具启动脚本

echo "🏇 内蒙古形象研究数据采集工具"
echo "================================"

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到Python3，请先安装Python"
    exit 1
fi

# 检查pip
if ! command -v pip3 &> /dev/null && ! command -v pip &> /dev/null; then
    echo "❌ 未找到pip，请先安装pip"
    exit 1
fi

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# 检查是否安装了依赖
if ! python3 -c "import streamlit" 2>/dev/null; then
    echo "📦 正在安装依赖..."
    pip3 install -r requirements.txt
fi

# 启动Streamlit应用
echo "🚀 启动应用..."
echo "📍 访问地址: http://localhost:8501"
echo ""

streamlit run app.py --server.headless true
