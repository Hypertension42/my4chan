#!/bin/bash
# 启动 4chan 项目脚本

echo "正在启动 4chan 项目..."

# 检查是否已安装依赖
if [ ! -f "requirements.txt" ]; then
    echo "错误: 未找到 requirements.txt 文件"
    exit 1
fi

# 安装依赖
echo "正在安装依赖..."
pip install -r requirements.txt

# 进入后端目录并启动服务器
cd be

echo "正在启动后端服务器..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000