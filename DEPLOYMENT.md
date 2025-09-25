# 对话整理MCP工具部署指南

## 快速部署

### 方式一：直接部署（推荐用于开发）

1. **克隆项目**
```bash
git clone <repository-url>
cd conversation-organizer-mcp
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **运行演示**
```bash
python3 demo.py
```

4. **启动MCP服务**
```bash
python3 main.py
```

### 方式二：Docker部署（推荐用于生产）

1. **使用Docker Compose（推荐）**
```bash
# 构建并启动
docker-compose up --build -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

2. **使用Docker命令**
```bash
# 构建镜像
docker build -t conversation-organizer-mcp .

# 运行容器
docker run -d \
  --name conversation-organizer \
  -v $(pwd)/documents:/app/documents \
  -p 8080:8080 \
  conversation-organizer-mcp
```

## 配置MCP客户端

### Cursor配置

在Cursor的MCP配置文件中添加：

```json
{
  "mcpServers": {
    "conversation-organizer": {
      "command": "python",
      "args": ["/path/to/conversation-organizer-mcp/main.py"],
      "env": {
        "DOCUMENT_PATH": "/path/to/your/documents"
      }
    }
  }
}
```

### Claude Desktop配置

在Claude Desktop的配置文件中添加：

```json
{
  "mcpServers": {
    "conversation-organizer": {
      "command": "python",
      "args": ["/path/to/conversation-organizer-mcp/main.py"]
    }
  }
}
```

## 使用方法

### 自动整理
正常对话，工具会自动在适当时机整理对话内容。

### 手动整理
在对话中说以下关键词之一即可触发：
- "整理对话"
- "整理"
- "总结"
- "梳理"
- "organize"
- "summarize"

### 配置命令
- `设置文档路径 /path/to/documents`
- `设置文档标题 我的产品规划`

## 环境变量

| 变量名 | 默认值 | 说明 |
|--------|--------|------|
| `DOCUMENT_PATH` | `./documents` | 文档保存路径 |
| `LOG_LEVEL` | `INFO` | 日志级别 |
| `AUTO_ORGANIZE` | `true` | 是否启用自动整理 |
| `QUALITY_THRESHOLD` | `0.7` | 内容质量阈值 |

## 故障排除

### 常见问题

1. **MCP连接失败**
   - 检查Python路径是否正确
   - 检查依赖是否安装完整
   - 查看日志文件

2. **文档保存失败**
   - 检查文档路径权限
   - 确保目录存在
   - 检查磁盘空间

3. **AI优化失败**
   - 检查网络连接
   - 查看错误日志
   - 尝试降低质量阈值

### 日志查看

```bash
# 查看应用日志
tail -f conversation_organizer.log

# 查看Docker日志
docker-compose logs -f conversation-organizer
```

### 性能优化

1. **调整配置参数**
   - 降低质量阈值以提高速度
   - 减少最大内容数量
   - 启用缓存

2. **资源限制**
   - 限制内存使用
   - 设置CPU限制
   - 优化磁盘I/O

## 监控和维护

### 健康检查

```bash
# 检查服务状态
curl http://localhost:8080/health

# 检查文档状态
python3 -c "
from document_manager import DocumentManager
import asyncio
async def check():
    dm = DocumentManager()
    status = await dm.get_status('./documents/test.md')
    print(status)
asyncio.run(check())
"
```

### 定期维护

1. **清理旧文档**
```bash
find ./documents -name "*.md" -mtime +30 -delete
```

2. **备份重要文档**
```bash
tar -czf documents_backup_$(date +%Y%m%d).tar.gz documents/
```

3. **更新依赖**
```bash
pip install -r requirements.txt --upgrade
```

## 安全考虑

1. **文件权限**
   - 限制文档目录访问权限
   - 使用非root用户运行

2. **网络安全**
   - 配置防火墙规则
   - 使用HTTPS（生产环境）

3. **数据保护**
   - 定期备份重要文档
   - 加密敏感信息

## 扩展开发

### 添加新功能

1. **自定义解析器**
```python
class CustomParser(ConversationParser):
    def parse(self, conversation_history):
        # 自定义解析逻辑
        pass
```

2. **自定义格式化器**
```python
class CustomFormatter(MarkdownFormatter):
    def format(self, document_structure):
        # 自定义格式化逻辑
        pass
```

### 集成其他服务

1. **数据库集成**
2. **云存储集成**
3. **通知服务集成**

## 支持

如果遇到问题，请：

1. 查看日志文件
2. 运行演示脚本测试
3. 检查配置是否正确
4. 提交Issue到GitHub

---

*最后更新：2024-09-24*

