#!/usr/bin/env python3
"""
Markdown格式化器
负责将文档结构格式化为Markdown格式
"""

import logging
from datetime import datetime
from typing import Dict, List, Any

logger = logging.getLogger(__name__)

class MarkdownFormatter:
    """Markdown格式化器"""
    
    def __init__(self):
        self.template = self._get_default_template()
    
    def format(self, document_structure) -> str:
        """格式化文档结构为Markdown"""
        try:
            # 构建文档内容
            content_parts = []
            
            # 标题
            content_parts.append(f"# {document_structure.metadata.title}")
            content_parts.append("")
            
            # 概述
            if document_structure.overview:
                content_parts.append("## 概述")
                content_parts.append(f"{document_structure.overview}")
                content_parts.append("")
            
            # 对话关键点
            if document_structure.key_points:
                content_parts.append("## 对话关键点")
                for point in document_structure.key_points:
                    content_parts.append(f"- {point}")
                content_parts.append("")
            
            # 详细思路
            if document_structure.technical_details:
                content_parts.append("## 详细思路")
                
                # 整体架构
                if any('架构' in detail or '设计' in detail for detail in document_structure.technical_details):
                    content_parts.append("### 整体架构")
                    for detail in document_structure.technical_details:
                        if '架构' in detail or '设计' in detail:
                            content_parts.append(f"- {detail}")
                    content_parts.append("")
                
                # 技术实现
                if any('技术' in detail or '实现' in detail or '代码' in detail for detail in document_structure.technical_details):
                    content_parts.append("### 技术实现")
                    for detail in document_structure.technical_details:
                        if '技术' in detail or '实现' in detail or '代码' in detail:
                            content_parts.append(f"- {detail}")
                    content_parts.append("")
                
                # 功能模块
                if any('功能' in detail or '模块' in detail for detail in document_structure.technical_details):
                    content_parts.append("### 功能模块")
                    for detail in document_structure.technical_details:
                        if '功能' in detail or '模块' in detail:
                            content_parts.append(f"- {detail}")
                    content_parts.append("")
            
            # 代码块
            if document_structure.code_blocks:
                content_parts.append("## 代码示例")
                for code_block in document_structure.code_blocks:
                    language = code_block.get('language', 'text')
                    code = code_block.get('code', '')
                    content_parts.append(f"```{language}")
                    content_parts.append(code)
                    content_parts.append("```")
                    content_parts.append("")
            
            # 参考资料
            if document_structure.references:
                content_parts.append("## 参考资料")
                for ref in document_structure.references:
                    content_parts.append(f"- {ref}")
                content_parts.append("")
            
            # 待办事项
            if document_structure.todo_items:
                content_parts.append("## 待办事项")
                for todo in document_structure.todo_items:
                    content_parts.append(f"- [ ] {todo}")
                content_parts.append("")
            
            # 文档元信息
            content_parts.append("---")
            content_parts.append(f"*最后更新时间：{document_structure.metadata.updated_at}*")
            content_parts.append(f"*文档版本：{document_structure.metadata.version}*")
            content_parts.append(f"*质量分数：{document_structure.metadata.quality_score:.2f}*")
            
            return "\n".join(content_parts)
            
        except Exception as e:
            logger.error(f"格式化文档失败: {e}")
            return self._create_fallback_document(document_structure)
    
    def _get_default_template(self) -> str:
        """获取默认模板"""
        return """# {title}

## 概述
{overview}

## 对话关键点
{key_points}

## 详细思路
### 整体架构
{architecture}

### 技术实现
{technical_implementation}

### 功能模块
{function_modules}

## 参考资料
{references}

## 待办事项
{todo_items}

---
*最后更新时间：{updated_at}*
"""
    
    def _create_fallback_document(self, document_structure) -> str:
        """创建备用文档"""
        return f"""# {document_structure.metadata.title}

## 概述
{document_structure.overview or '暂无概述'}

## 对话关键点
{self._format_list(document_structure.key_points)}

## 详细思路
{self._format_list(document_structure.technical_details)}

## 参考资料
{self._format_list(document_structure.references)}

---
*最后更新时间：{document_structure.metadata.updated_at}*
"""
    
    def _format_list(self, items: List[str]) -> str:
        """格式化列表"""
        if not items:
            return "暂无内容"
        
        return "\n".join(f"- {item}" for item in items)
    
    def format_code_block(self, code: str, language: str = "text") -> str:
        """格式化代码块"""
        return f"```{language}\n{code}\n```"
    
    def format_table(self, headers: List[str], rows: List[List[str]]) -> str:
        """格式化表格"""
        if not headers or not rows:
            return ""
        
        # 表头
        table_lines = ["| " + " | ".join(headers) + " |"]
        table_lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
        
        # 数据行
        for row in rows:
            table_lines.append("| " + " | ".join(row) + " |")
        
        return "\n".join(table_lines)
    
    def format_quote(self, text: str) -> str:
        """格式化引用"""
        lines = text.split('\n')
        quoted_lines = [f"> {line}" for line in lines]
        return "\n".join(quoted_lines)
    
    def format_emphasis(self, text: str, style: str = "bold") -> str:
        """格式化强调"""
        if style == "bold":
            return f"**{text}**"
        elif style == "italic":
            return f"*{text}*"
        elif style == "code":
            return f"`{text}`"
        else:
            return text
    
    def format_link(self, text: str, url: str) -> str:
        """格式化链接"""
        return f"[{text}]({url})"
    
    def format_image(self, alt_text: str, url: str, title: str = "") -> str:
        """格式化图片"""
        if title:
            return f"![{alt_text}]({url} \"{title}\")"
        else:
            return f"![{alt_text}]({url})"
    
    def format_heading(self, text: str, level: int = 1) -> str:
        """格式化标题"""
        if level < 1 or level > 6:
            level = 1
        
        return f"{'#' * level} {text}"
    
    def format_list_item(self, text: str, checked: bool = False) -> str:
        """格式化列表项"""
        if checked:
            return f"- [x] {text}"
        else:
            return f"- [ ] {text}"
    
    def format_horizontal_rule(self) -> str:
        """格式化水平分割线"""
        return "---"
    
    def format_line_break(self) -> str:
        """格式化换行"""
        return "\n"
    
    def format_paragraph(self, text: str) -> str:
        """格式化段落"""
        return f"{text}\n"
    
    def format_blockquote(self, text: str) -> str:
        """格式化块引用"""
        lines = text.split('\n')
        quoted_lines = [f"> {line}" for line in lines]
        return "\n".join(quoted_lines) + "\n"

