#!/usr/bin/env python3
"""
对话整理MCP工具 - 主服务器文件
用于Cursor等MCP兼容工具的对话整理功能
"""

import asyncio
import json
import logging
import os
import sys
from typing import Any, Dict, List, Optional

from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolRequest,
    CallToolResult,
    ListToolsRequest,
    ListToolsResult,
    Tool,
    TextContent,
)

# 导入自定义模块
from conversation_parser import ConversationParser
from ai_processor import AIProcessor
from document_manager import DocumentManager
from formatter import MarkdownFormatter
from config import Config

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ConversationOrganizerMCP:
    """对话整理MCP工具主类"""
    
    def __init__(self):
        self.server = Server("conversation-organizer")
        self.config = Config()
        self.conversation_parser = ConversationParser()
        self.ai_processor = AIProcessor()
        self.document_manager = DocumentManager()
        self.formatter = MarkdownFormatter()
        
        # 注册工具
        self._register_tools()
    
    def _register_tools(self):
        """注册MCP工具"""
        
        @self.server.list_tools()
        async def list_tools() -> ListToolsResult:
            """列出可用工具"""
            return ListToolsResult(
                tools=[
                    Tool(
                        name="auto_organize",
                        description="自动整理当前对话内容到文档",
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "conversation_history": {
                                    "type": "array",
                                    "description": "对话历史记录",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "role": {"type": "string"},
                                            "content": {"type": "string"}
                                        }
                                    }
                                },
                                "document_path": {
                                    "type": "string",
                                    "description": "文档保存路径（可选）"
                                },
                                "title": {
                                    "type": "string", 
                                    "description": "文档标题（可选）"
                                }
                            },
                            "required": ["conversation_history"]
                        }
                    ),
                    Tool(
                        name="manual_organize",
                        description="手动触发对话整理",
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "conversation_history": {
                                    "type": "array",
                                    "description": "对话历史记录",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "role": {"type": "string"},
                                            "content": {"type": "string"}
                                        }
                                    }
                                },
                                "document_path": {
                                    "type": "string",
                                    "description": "文档保存路径（可选）"
                                },
                                "title": {
                                    "type": "string",
                                    "description": "文档标题（可选）"
                                }
                            },
                            "required": ["conversation_history"]
                        }
                    ),
                    Tool(
                        name="set_document_path",
                        description="设置文档保存路径",
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "path": {
                                    "type": "string",
                                    "description": "文档保存路径"
                                }
                            },
                            "required": ["path"]
                        }
                    ),
                    Tool(
                        name="set_document_title",
                        description="设置文档标题",
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "title": {
                                    "type": "string",
                                    "description": "文档标题"
                                }
                            },
                            "required": ["title"]
                        }
                    ),
                    Tool(
                        name="get_document_status",
                        description="获取文档状态信息",
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "document_path": {
                                    "type": "string",
                                    "description": "文档路径"
                                }
                            },
                            "required": ["document_path"]
                        }
                    )
                ]
            )
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
            """调用工具"""
            try:
                if name == "auto_organize":
                    return await self._auto_organize(arguments)
                elif name == "manual_organize":
                    return await self._manual_organize(arguments)
                elif name == "set_document_path":
                    return await self._set_document_path(arguments)
                elif name == "set_document_title":
                    return await self._set_document_title(arguments)
                elif name == "get_document_status":
                    return await self._get_document_status(arguments)
                else:
                    raise ValueError(f"未知工具: {name}")
            except Exception as e:
                logger.error(f"工具调用失败: {e}")
                return CallToolResult(
                    content=[TextContent(type="text", text=f"错误: {str(e)}")]
                )
    
    async def _auto_organize(self, arguments: Dict[str, Any]) -> CallToolResult:
        """自动整理对话"""
        conversation_history = arguments.get("conversation_history", [])
        document_path = arguments.get("document_path")
        title = arguments.get("title")
        
        try:
            # 解析对话内容
            parsed_content = self.conversation_parser.parse(conversation_history)
            
            # AI处理优化
            optimized_content = await self.ai_processor.optimize(parsed_content)
            
            # 全局文档重构
            document_path = document_path or self.config.get_document_path()
            title = title or self.config.get_document_title()
            
            updated_document = await self.document_manager.global_reconstruct(
                optimized_content, document_path, title
            )
            
            # 格式化输出
            formatted_document = self.formatter.format(updated_document)
            
            # 保存文档
            await self.document_manager.save_document(formatted_document, document_path)
            
            return CallToolResult(
                content=[TextContent(
                    type="text", 
                    text=f"对话已自动整理并保存到: {document_path}"
                )]
            )
            
        except Exception as e:
            logger.error(f"自动整理失败: {e}")
            return CallToolResult(
                content=[TextContent(type="text", text=f"自动整理失败: {str(e)}")]
            )
    
    async def _manual_organize(self, arguments: Dict[str, Any]) -> CallToolResult:
        """手动整理对话"""
        # 手动整理与自动整理逻辑相同，但触发方式不同
        return await self._auto_organize(arguments)
    
    async def _set_document_path(self, arguments: Dict[str, Any]) -> CallToolResult:
        """设置文档路径"""
        path = arguments.get("path")
        self.config.set_document_path(path)
        return CallToolResult(
            content=[TextContent(type="text", text=f"文档路径已设置为: {path}")]
        )
    
    async def _set_document_title(self, arguments: Dict[str, Any]) -> CallToolResult:
        """设置文档标题"""
        title = arguments.get("title")
        self.config.set_document_title(title)
        return CallToolResult(
            content=[TextContent(type="text", text=f"文档标题已设置为: {title}")]
        )
    
    async def _get_document_status(self, arguments: Dict[str, Any]) -> CallToolResult:
        """获取文档状态"""
        document_path = arguments.get("document_path")
        status = await self.document_manager.get_status(document_path)
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(status, ensure_ascii=False, indent=2))]
        )

async def main():
    """主函数"""
    organizer = ConversationOrganizerMCP()
    
    # 启动MCP服务器
    async with stdio_server() as (read_stream, write_stream):
        await organizer.server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="conversation-organizer",
                server_version="1.0.0",
                capabilities=organizer.server.get_capabilities(
                    notification_options=None,
                    experimental_capabilities=None
                )
            )
        )

if __name__ == "__main__":
    asyncio.run(main())

