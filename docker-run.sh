#!/bin/bash
# 对话整理MCP工具Docker运行脚本

echo "对话整理MCP工具Docker部署脚本"

# 检查Docker是否安装
if ! command -v docker &> /dev/null; then
    echo "错误: 未找到Docker，请先安装Docker"
    exit 1
fi

# 检查Docker Compose是否安装
if ! command -v docker-compose &> /dev/null; then
    echo "错误: 未找到Docker Compose，请先安装Docker Compose"
    exit 1
fi

# 创建必要的目录
echo "创建必要的目录..."
mkdir -p documents
mkdir -p config
mkdir -p logs

# 设置权限
chmod 755 documents
chmod 755 config
chmod 755 logs

# 选择运行模式
echo "请选择运行模式:"
echo "1) 构建并运行 (推荐)"
echo "2) 仅运行 (如果已构建)"
echo "3) 停止服务"
echo "4) 查看日志"
echo "5) 清理容器和镜像"

read -p "请输入选择 (1-5): " choice

case $choice in
    1)
        echo "构建并运行服务..."
        docker-compose up --build -d
        echo "服务已启动！"
        echo "访问 http://localhost:8080 查看服务状态"
        ;;
    2)
        echo "运行服务..."
        docker-compose up -d
        echo "服务已启动！"
        ;;
    3)
        echo "停止服务..."
        docker-compose down
        echo "服务已停止！"
        ;;
    4)
        echo "查看服务日志..."
        docker-compose logs -f
        ;;
    5)
        echo "清理容器和镜像..."
        docker-compose down --rmi all --volumes --remove-orphans
        echo "清理完成！"
        ;;
    *)
        echo "无效选择，退出"
        exit 1
        ;;
esac

echo "操作完成！"

