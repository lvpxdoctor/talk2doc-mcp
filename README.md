# Talk2Doc MCP 工具

一个智能的对话转文档工具，专为 Cursor 等 MCP 兼容工具设计。能够自动将对话内容整理成结构化文档，支持持续优化和智能重构。

## ✨ 功能特性

### 🎯 核心功能
- **🤖 智能触发**：对话观点结束时自动触发，关键词手动触发
- **📝 结构化整理**：类似公众号文章的结构化呈现
- **🧠 AI辅助优化**：利用MCP对话框的AI能力优化内容整理质量
- **📁 多文档管理**：每个chat窗口对应独立文档
- **💻 代码支持**：自动识别并格式化为Markdown代码块
- **🔄 全局文档重构**：每次更新都重新审视整个文档结构，保持逻辑性和完整性

### 🚀 使用场景
- **产品规划**：将产品讨论整理成规划文档
- **技术讨论**：将技术方案讨论整理成技术文档
- **会议记录**：将会议对话整理成会议纪要
- **学习笔记**：将学习讨论整理成知识文档
- **项目管理**：将项目讨论整理成项目文档

### 🛠️ 技术特性
- **🐍 Python实现**：基于Python 3.8+开发
- **🔌 MCP协议**：完全兼容MCP协议标准
- **🐳 Docker支持**：提供Docker和Docker Compose部署方式
- **⚙️ 配置灵活**：支持多种配置选项
- **🛡️ 错误处理**：完善的错误处理和日志记录

## 🚀 快速开始

> 💡 **新用户推荐**：查看 [快速开始指南](QUICK_START.md) 获得更详细的上手指南

### 方式一：直接部署

1. **克隆项目**
```bash
git clone <repository-url>
cd talk2doc-mcp
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **配置MCP**
在Cursor的MCP配置文件中添加：
```json
{
  "mcpServers": {
    "talk2doc": {
      "command": "python",
      "args": ["/path/to/talk2doc-mcp/main.py"]
    }
  }
}
```

4. **启动服务**
```bash
python main.py
```

### 方式二：Docker部署

1. **构建镜像**
```bash
docker build -t talk2doc-mcp .
```

2. **运行容器**
```bash
docker run -d \
  --name talk2doc \
  -v /path/to/documents:/app/documents \
  -p 8080:8080 \
  talk2doc-mcp
```

3. **使用Docker Compose**
```bash
docker-compose up -d
```

## 📖 使用方法

### 🤖 自动整理
正常对话，工具会自动在适当时机整理对话内容。

### 🎯 手动整理
在对话中说以下关键词之一即可触发：
- "整理对话"
- "总结一下"
- "梳理内容"
- "organize"
- "summarize"

### ⚙️ 设置配置
- **设置文档路径**：`设置文档路径 /path/to/documents`
- **设置文档标题**：`设置文档标题 我的产品规划`

## 💡 使用示例

### 示例1：产品规划讨论
```
用户：我想开发一个AI聊天机器人
AI：好的，我们来规划一下这个项目...
用户：需要考虑用户界面、后端API、数据库设计
AI：让我详细分析每个模块...
[对话结束，自动生成结构化文档]
```

### 示例2：技术方案讨论
```
用户：整理对话
AI：正在整理技术方案讨论...
[生成包含代码示例的技术文档]
```

### 示例3：会议记录整理
```
用户：总结一下今天的会议内容
AI：正在整理会议记录...
[生成结构化的会议纪要]
```

## 文档结构

整理后的文档采用以下结构：

```markdown
# [主题名称]

## 概述
- 项目背景
- 核心目标
- 主要价值

## 对话关键点
- 关键点1：[具体内容]
- 关键点2：[具体内容]

## 详细思路
### 整体架构
[整体思路描述]

### 技术实现
[技术细节说明，包含代码块]

### 功能模块
[功能点详细说明]

## 参考资料
- 文档中涉及的相关链接
- 重要信息

## 待办事项
- [ ] 任务1
- [ ] 任务2

---
*最后更新时间：[时间戳]*
```

## 配置选项

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| `document_path` | `./documents` | 文档保存路径 |
| `document_title` | `对话整理文档` | 默认文档标题 |
| `auto_organize` | `true` | 是否启用自动整理 |
| `quality_threshold` | `0.7` | 内容质量阈值 |
| `max_key_points` | `10` | 最大关键点数量 |
| `max_technical_details` | `15` | 最大技术细节数量 |
| `max_decisions` | `8` | 最大决策数量 |
| `max_todo_items` | `5` | 最大待办事项数量 |
| `log_level` | `INFO` | 日志级别 |
| `enable_ai_optimization` | `true` | 是否启用AI优化 |

## API接口

### 工具列表

| 工具名 | 描述 | 参数 |
|--------|------|------|
| `auto_organize` | 自动整理对话 | `conversation_history`, `document_path?`, `title?` |
| `manual_organize` | 手动整理对话 | `conversation_history`, `document_path?`, `title?` |
| `set_document_path` | 设置文档路径 | `path` |
| `set_document_title` | 设置文档标题 | `title` |
| `get_document_status` | 获取文档状态 | `document_path` |

## 开发指南

### 项目结构
```
talk2doc-mcp/
├── main.py                 # MCP服务器主文件
├── conversation_parser.py  # 对话内容解析
├── ai_processor.py        # AI内容处理
├── document_manager.py    # 文档管理
├── formatter.py          # Markdown格式化
├── config.py             # 配置文件
├── talk2doc_config.json  # 配置文件
├── requirements.txt      # 依赖包
├── setup.py             # 安装脚本
├── test_talk2doc.py     # 测试文件
├── demo.py              # 演示脚本
├── Dockerfile           # Docker镜像构建文件
├── docker-compose.yml   # Docker Compose配置
├── Makefile            # 构建脚本
├── .gitignore          # Git忽略文件
├── README.md           # 使用说明
├── QUICK_START.md      # 快速开始指南
├── API.md              # API文档
├── DEPLOYMENT.md       # 部署指南
└── PROJECT_SUMMARY.md  # 项目总结
```

### 开发环境设置
```bash
# 安装开发依赖
make install-dev

# 运行测试
make test

# 代码格式化
make format

# 代码检查
make lint

# 清理临时文件
make clean
```

### 使用 Makefile
项目提供了 Makefile 来简化常用操作：

```bash
# 查看所有可用命令
make help

# 安装依赖
make install

# 运行测试
make test

# 运行服务
make run

# Docker 操作
make docker-build
make docker-run
make docker-stop
```

## 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 支持

如果您遇到问题或有建议，请：

1. 查看 [文档](https://conversation-organizer.readthedocs.io/)
2. 搜索 [已知问题](https://github.com/conversation-organizer/conversation-organizer-mcp/issues)
3. 创建 [新问题](https://github.com/conversation-organizer/conversation-organizer-mcp/issues/new)

## 更新日志

### v1.0.0 (2024-01-01)
- 初始版本发布
- 支持自动和手动对话整理
- 支持全局文档重构
- 支持Docker部署
- 支持多种配置选项

---

*此文档将在对话过程中持续更新和完善*

