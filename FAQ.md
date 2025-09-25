# Talk2Doc MCP 常见问题

## 安装和配置

### Q: 如何安装 Talk2Doc MCP 工具？

A: 请参考 [快速开始指南](QUICK_START.md) 或 [完整文档](README.md)。

```bash
# 克隆项目
git clone <repository-url>
cd talk2doc-mcp

# 安装依赖
make install

# 配置 MCP 客户端
# 在 Cursor 中添加 MCP 配置
```

### Q: 支持哪些 MCP 客户端？

A: 目前支持：
- Cursor
- Claude Desktop
- 其他兼容 MCP 协议的客户端

### Q: 如何配置文档保存路径？

A: 有两种方式：

1. **通过命令设置**：
   ```
   设置文档路径 /path/to/your/documents
   ```

2. **通过配置文件**：
   修改 `talk2doc_config.json` 中的 `document_path` 字段

## 使用问题

### Q: 如何触发对话整理？

A: 有两种触发方式：

1. **自动触发**：对话观点结束时自动触发
2. **手动触发**：说以下关键词之一：
   - "整理对话"
   - "总结一下"
   - "梳理内容"
   - "organize"
   - "summarize"

### Q: 生成的文档保存在哪里？

A: 默认保存在 `./documents` 目录下，可以通过配置修改。

### Q: 如何自定义文档标题？

A: 使用命令：
```
设置文档标题 我的项目规划
```

### Q: 支持哪些文档格式？

A: 目前支持 Markdown 格式，包含：
- 结构化标题
- 代码块
- 列表
- 表格
- 链接

## 故障排除

### Q: MCP 连接失败怎么办？

A: 检查以下几点：

1. **Python 环境**：
   ```bash
   python --version  # 确保是 Python 3.8+
   ```

2. **依赖安装**：
   ```bash
   pip install -r requirements.txt
   ```

3. **路径配置**：确保 MCP 配置中的路径正确

4. **查看日志**：检查错误日志获取详细信息

### Q: 文档保存失败怎么办？

A: 检查以下几点：

1. **目录权限**：确保有写入权限
2. **磁盘空间**：检查磁盘空间是否充足
3. **路径存在**：确保目录存在
4. **文件权限**：检查文件是否被占用

### Q: AI 优化失败怎么办？

A: 可能的原因和解决方案：

1. **网络问题**：检查网络连接
2. **配置问题**：降低质量阈值
3. **内容问题**：检查对话内容是否有效

### Q: 如何查看详细日志？

A: 查看日志文件：
```bash
# 查看应用日志
tail -f talk2doc.log

# 查看 Docker 日志
docker-compose logs -f talk2doc
```

## 性能优化

### Q: 如何提高处理速度？

A: 可以调整以下配置：

1. **降低质量阈值**：
   ```json
   {
     "quality_threshold": 0.5
   }
   ```

2. **减少内容数量**：
   ```json
   {
     "max_key_points": 5,
     "max_technical_details": 10
   }
   ```

3. **禁用 AI 优化**：
   ```json
   {
     "enable_ai_optimization": false
   }
   ```

### Q: 如何减少内存使用？

A: 建议：

1. 定期清理旧文档
2. 使用较小的质量阈值
3. 限制最大内容数量

## 功能扩展

### Q: 如何添加自定义触发词？

A: 修改 `talk2doc_config.json` 中的 `manual_organize_keywords` 数组：

```json
{
  "manual_organize_keywords": [
    "整理对话",
    "总结",
    "我的自定义触发词"
  ]
}
```

### Q: 如何自定义文档模板？

A: 目前支持默认模板，未来版本将支持自定义模板。

### Q: 如何集成到其他工具？

A: 通过 MCP 协议集成，参考 [API 文档](API.md)。

## 开发相关

### Q: 如何贡献代码？

A: 请参考 [贡献指南](README.md#贡献指南)。

### Q: 如何运行测试？

A: 使用 Makefile：
```bash
make test
```

### Q: 如何构建 Docker 镜像？

A: 使用 Makefile：
```bash
make docker-build
```

## 其他问题

### Q: 是否支持多语言？

A: 目前主要支持中文，未来版本将支持更多语言。

### Q: 是否支持团队协作？

A: 目前是单用户工具，未来版本将支持团队协作功能。

### Q: 如何备份文档？

A: 建议定期备份 `documents` 目录：
```bash
tar -czf documents_backup_$(date +%Y%m%d).tar.gz documents/
```

---

如果您的问题没有在这里找到答案，请：

1. 查看 [完整文档](README.md)
2. 提交 [Issue](https://github.com/talk2doc/talk2doc-mcp/issues)
3. 参与 [讨论](https://github.com/talk2doc/talk2doc-mcp/discussions)

---

*最后更新：2024-01-01*
