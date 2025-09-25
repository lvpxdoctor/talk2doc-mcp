#!/usr/bin/env python3
"""
Talk2Doc MCP 服务器 - 简化版本
解决架构兼容性问题
"""

import asyncio
import json
import logging
import os
import sys
from typing import Any, Dict, List, Optional

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Talk2DocMCPServer:
    """Talk2Doc MCP 服务器"""
    
    def __init__(self):
        self.document_path = os.getenv("DOCUMENT_PATH", "./documents")
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        
        # 确保文档目录存在
        os.makedirs(self.document_path, exist_ok=True)
        
        logger.info(f"Talk2Doc MCP 服务器启动")
        logger.info(f"文档路径: {self.document_path}")
        logger.info(f"日志级别: {self.log_level}")
    
    async def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """处理 MCP 请求"""
        try:
            method = request.get("method")
            params = request.get("params", {})
            
            if method == "initialize":
                return await self.handle_initialize(params)
            elif method == "tools/list":
                return await self.handle_list_tools(params)
            elif method == "tools/call":
                return await self.handle_call_tool(params)
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": request.get("id"),
                    "error": {
                        "code": -32601,
                        "message": f"Method not found: {method}"
                    }
                }
        except Exception as e:
            logger.error(f"处理请求时出错: {e}")
            return {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "error": {
                    "code": -32603,
                    "message": f"Internal error: {str(e)}"
                }
            }
    
    async def handle_initialize(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """处理初始化请求"""
        return {
            "jsonrpc": "2.0",
            "id": params.get("id"),
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {
                        "listChanged": True
                    }
                },
                "serverInfo": {
                    "name": "talk2doc",
                    "version": "1.0.0"
                }
            }
        }
    
    async def handle_list_tools(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """处理工具列表请求"""
        tools = [
            {
                "name": "auto_organize",
                "description": "自动整理对话内容",
                "inputSchema": {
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
                            "description": "文档保存路径"
                        },
                        "title": {
                            "type": "string",
                            "description": "文档标题"
                        }
                    },
                    "required": ["conversation_history"]
                }
            },
            {
                "name": "manual_organize",
                "description": "手动触发对话内容整理",
                "inputSchema": {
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
                            "description": "文档保存路径"
                        },
                        "title": {
                            "type": "string",
                            "description": "文档标题"
                        }
                    },
                    "required": ["conversation_history"]
                }
            },
            {
                "name": "set_document_path",
                "description": "设置文档保存路径",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "path": {
                            "type": "string",
                            "description": "新的文档保存路径"
                        }
                    },
                    "required": ["path"]
                }
            },
            {
                "name": "set_document_title",
                "description": "设置当前对话的文档标题",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "title": {
                            "type": "string",
                            "description": "新的文档标题"
                        }
                    },
                    "required": ["title"]
                }
            }
        ]
        
        return {
            "jsonrpc": "2.0",
            "id": params.get("id"),
            "result": {
                "tools": tools
            }
        }
    
    async def handle_call_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """处理工具调用请求"""
        tool_name = params.get("name")
        arguments = params.get("arguments", {})
        
        try:
            if tool_name == "auto_organize":
                result = await self.auto_organize(arguments)
            elif tool_name == "manual_organize":
                result = await self.manual_organize(arguments)
            elif tool_name == "set_document_path":
                result = await self.set_document_path(arguments)
            elif tool_name == "set_document_title":
                result = await self.set_document_title(arguments)
            else:
                raise ValueError(f"未知工具: {tool_name}")
            
            return {
                "jsonrpc": "2.0",
                "id": params.get("id"),
                "result": {
                    "content": [
                        {
                            "type": "text",
                            "text": result
                        }
                    ]
                }
            }
        except Exception as e:
            logger.error(f"调用工具 {tool_name} 时出错: {e}")
            return {
                "jsonrpc": "2.0",
                "id": params.get("id"),
                "error": {
                    "code": -32603,
                    "message": f"Tool execution error: {str(e)}"
                }
            }
    
    async def auto_organize(self, arguments: Dict[str, Any]) -> str:
        """自动整理对话内容"""
        conversation_history = arguments.get("conversation_history", [])
        document_path = arguments.get("document_path", self.document_path)
        title = arguments.get("title", "Talk2Doc 对话整理")
        
        # 简单的对话整理逻辑
        content = f"# {title}\n\n"
        content += f"## 对话记录\n\n"
        
        for i, message in enumerate(conversation_history, 1):
            role = message.get("role", "unknown")
            text = message.get("content", "")
            content += f"### {i}. {role}\n\n{text}\n\n"
        
        content += f"## 总结\n\n"
        content += f"本次对话共包含 {len(conversation_history)} 条消息。\n"
        
        # 保存文档
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"talk2doc_{timestamp}.md"
        filepath = os.path.join(document_path, filename)
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        
        return f"✅ 对话已自动整理并保存到: {filepath}"
    
    async def manual_organize(self, arguments: Dict[str, Any]) -> str:
        """手动触发对话内容整理"""
        return await self.auto_organize(arguments)
    
    async def set_document_path(self, arguments: Dict[str, Any]) -> str:
        """设置文档保存路径"""
        path = arguments.get("path")
        if not path:
            return "❌ 路径不能为空"
        
        # 创建目录
        os.makedirs(path, exist_ok=True)
        self.document_path = path
        
        return f"✅ 文档保存路径已设置为: {path}"
    
    async def set_document_title(self, arguments: Dict[str, Any]) -> str:
        """设置文档标题"""
        title = arguments.get("title")
        if not title:
            return "❌ 标题不能为空"
        
        return f"✅ 文档标题已设置为: {title}"

async def main():
    """主函数"""
    server = Talk2DocMCPServer()
    
    logger.info("Talk2Doc MCP 服务器启动，等待连接...")
    
    try:
        while True:
            # 从标准输入读取 JSON-RPC 请求
            line = await asyncio.get_event_loop().run_in_executor(None, sys.stdin.readline)
            if not line:
                break
            
            try:
                request = json.loads(line.strip())
                response = await server.handle_request(request)
                print(json.dumps(response, ensure_ascii=False))
                sys.stdout.flush()
            except json.JSONDecodeError:
                logger.error(f"无效的 JSON: {line}")
            except Exception as e:
                logger.error(f"处理请求时出错: {e}")
    
    except KeyboardInterrupt:
        logger.info("服务器停止")
    except Exception as e:
        logger.error(f"服务器错误: {e}")

if __name__ == "__main__":
    asyncio.run(main())
