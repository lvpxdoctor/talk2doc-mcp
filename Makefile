# Talk2Doc MCP 工具 Makefile

.PHONY: help install test clean run docker-build docker-run docker-stop

# 默认目标
help:
	@echo "Talk2Doc MCP 工具可用命令:"
	@echo "  install      - 安装依赖"
	@echo "  test         - 运行测试"
	@echo "  clean        - 清理临时文件"
	@echo "  run          - 运行服务"
	@echo "  docker-build - 构建 Docker 镜像"
	@echo "  docker-run   - 运行 Docker 容器"
	@echo "  docker-stop  - 停止 Docker 容器"

# 安装依赖
install:
	pip install -r requirements.txt

# 安装开发依赖
install-dev:
	pip install -r requirements.txt[dev]

# 运行测试
test:
	python -m pytest test_talk2doc.py -v --tb=short

# 运行代码质量检查
lint:
	python -m black --check .
	python -m flake8 . --max-line-length=100 --ignore=E203,W503
	python -m mypy . --ignore-missing-imports

# 格式化代码
format:
	python -m black .

# 清理临时文件
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type f -name "*.log" -delete
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/

# 运行服务
run:
	python main.py

# 构建 Docker 镜像
docker-build:
	docker build -t talk2doc-mcp .

# 运行 Docker 容器
docker-run:
	docker-compose up -d

# 停止 Docker 容器
docker-stop:
	docker-compose down

# 查看 Docker 日志
docker-logs:
	docker-compose logs -f

# 清理 Docker
docker-clean:
	docker-compose down --rmi all --volumes --remove-orphans
