#!/bin/bash
# 对话整理MCP工具测试运行脚本

echo "开始运行对话整理MCP工具测试..."

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3"
    exit 1
fi

# 检查pip
if ! command -v pip3 &> /dev/null; then
    echo "错误: 未找到pip3"
    exit 1
fi

# 安装依赖
echo "安装测试依赖..."
pip3 install -r requirements.txt

# 运行测试
echo "运行单元测试..."
python3 -m pytest test_conversation_organizer.py -v --tb=short

# 运行代码质量检查
echo "运行代码质量检查..."

# 检查代码格式
echo "检查代码格式..."
python3 -m black --check .

# 检查代码风格
echo "检查代码风格..."
python3 -m flake8 . --max-line-length=100 --ignore=E203,W503

# 检查类型注解
echo "检查类型注解..."
python3 -m mypy . --ignore-missing-imports

echo "测试完成！"

