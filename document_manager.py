#!/usr/bin/env python3
"""
全局文档管理器
负责文档的读写、全局重构、去重等操作
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict

logger = logging.getLogger(__name__)

@dataclass
class DocumentMetadata:
    """文档元数据"""
    title: str
    created_at: str
    updated_at: str
    version: int
    quality_score: float
    word_count: int
    key_points_count: int
    decisions_count: int

@dataclass
class DocumentStructure:
    """文档结构"""
    overview: str
    key_points: List[str]
    technical_details: List[str]
    code_blocks: List[Dict[str, str]]
    decisions: List[str]
    references: List[str]
    todo_items: List[str]
    metadata: DocumentMetadata

class DocumentManager:
    """全局文档管理器"""
    
    def __init__(self):
        self.default_document_path = "./documents"
        self.ensure_document_directory()
    
    def ensure_document_directory(self):
        """确保文档目录存在"""
        if not os.path.exists(self.default_document_path):
            os.makedirs(self.default_document_path)
    
    async def global_reconstruct(
        self, 
        optimized_content, 
        document_path: str, 
        title: str
    ) -> DocumentStructure:
        """全局文档重构"""
        try:
            # 读取现有文档
            existing_document = await self._read_existing_document(document_path)
            
            # 合并新内容
            merged_content = await self._merge_content(existing_document, optimized_content)
            
            # 全局去重和优化
            cleaned_content = await self._clean_and_optimize(merged_content)
            
            # 生成文档结构
            document_structure = await self._create_document_structure(
                cleaned_content, title, document_path
            )
            
            return document_structure
            
        except Exception as e:
            logger.error(f"全局文档重构失败: {e}")
            # 返回基础文档结构
            return await self._create_document_structure(optimized_content, title, document_path)
    
    async def _read_existing_document(self, document_path: str) -> Optional[DocumentStructure]:
        """读取现有文档"""
        try:
            if not os.path.exists(document_path):
                return None
            
            with open(document_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 解析现有文档
            return await self._parse_existing_document(content)
            
        except Exception as e:
            logger.error(f"读取现有文档失败: {e}")
            return None
    
    async def _parse_existing_document(self, content: str) -> DocumentStructure:
        """解析现有文档"""
        # 简单的文档解析逻辑
        lines = content.split('\n')
        
        overview = ""
        key_points = []
        technical_details = []
        code_blocks = []
        decisions = []
        references = []
        todo_items = []
        
        current_section = None
        
        for line in lines:
            line = line.strip()
            
            if line.startswith('# '):
                # 标题
                continue
            elif line.startswith('## 概述'):
                current_section = 'overview'
                continue
            elif line.startswith('## 对话关键点'):
                current_section = 'key_points'
                continue
            elif line.startswith('## 详细思路'):
                current_section = 'technical_details'
                continue
            elif line.startswith('## 参考资料'):
                current_section = 'references'
                continue
            elif line.startswith('## 待办事项'):
                current_section = 'todo_items'
                continue
            elif line.startswith('- '):
                # 列表项
                item = line[2:].strip()
                if current_section == 'key_points':
                    key_points.append(item)
                elif current_section == 'technical_details':
                    technical_details.append(item)
                elif current_section == 'decisions':
                    decisions.append(item)
                elif current_section == 'references':
                    references.append(item)
                elif current_section == 'todo_items':
                    todo_items.append(item)
            elif line and current_section == 'overview':
                overview += line + " "
        
        # 创建元数据
        metadata = DocumentMetadata(
            title="现有文档",
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat(),
            version=1,
            quality_score=0.5,
            word_count=len(content),
            key_points_count=len(key_points),
            decisions_count=len(decisions)
        )
        
        return DocumentStructure(
            overview=overview.strip(),
            key_points=key_points,
            technical_details=technical_details,
            code_blocks=code_blocks,
            decisions=decisions,
            references=references,
            todo_items=todo_items,
            metadata=metadata
        )
    
    async def _merge_content(
        self, 
        existing_document: Optional[DocumentStructure], 
        new_content
    ) -> Dict[str, Any]:
        """合并内容"""
        if not existing_document:
            # 没有现有文档，直接使用新内容
            return {
                'overview': new_content.overview,
                'key_points': new_content.key_points,
                'technical_details': new_content.technical_details,
                'code_blocks': new_content.code_blocks,
                'decisions': new_content.decisions,
                'references': new_content.references,
                'todo_items': new_content.todo_items
            }
        
        # 合并概述
        merged_overview = await self._merge_overview(
            existing_document.overview, new_content.overview
        )
        
        # 合并关键点
        merged_key_points = await self._merge_lists(
            existing_document.key_points, new_content.key_points
        )
        
        # 合并技术细节
        merged_technical_details = await self._merge_lists(
            existing_document.technical_details, new_content.technical_details
        )
        
        # 合并代码块
        merged_code_blocks = await self._merge_code_blocks(
            existing_document.code_blocks, new_content.code_blocks
        )
        
        # 合并决策
        merged_decisions = await self._merge_lists(
            existing_document.decisions, new_content.decisions
        )
        
        # 合并参考资料
        merged_references = await self._merge_lists(
            existing_document.references, new_content.references
        )
        
        # 合并待办事项
        merged_todo_items = await self._merge_lists(
            existing_document.todo_items, new_content.todo_items
        )
        
        return {
            'overview': merged_overview,
            'key_points': merged_key_points,
            'technical_details': merged_technical_details,
            'code_blocks': merged_code_blocks,
            'decisions': merged_decisions,
            'references': merged_references,
            'todo_items': merged_todo_items
        }
    
    async def _merge_overview(self, existing: str, new: str) -> str:
        """合并概述"""
        if not existing:
            return new
        if not new:
            return existing
        
        # 简单的合并逻辑
        if len(new) > len(existing):
            return new
        else:
            return existing + " " + new
    
    async def _merge_lists(self, existing: List[str], new: List[str]) -> List[str]:
        """合并列表"""
        merged = existing.copy()
        
        for item in new:
            if item not in merged:
                merged.append(item)
        
        return merged
    
    async def _merge_code_blocks(self, existing: List[Dict], new: List[Dict]) -> List[Dict]:
        """合并代码块"""
        merged = existing.copy()
        
        for new_block in new:
            # 检查是否已存在相似的代码块
            is_duplicate = False
            for existing_block in merged:
                if (existing_block.get('language') == new_block.get('language') and
                    existing_block.get('code') == new_block.get('code')):
                    is_duplicate = True
                    break
            
            if not is_duplicate:
                merged.append(new_block)
        
        return merged
    
    async def _clean_and_optimize(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """清理和优化内容"""
        cleaned_content = {}
        
        for key, value in content.items():
            if isinstance(value, list):
                # 去重列表，但跳过字典类型的元素
                unique_items = []
                for item in value:
                    if isinstance(item, dict):
                        # 对于字典，使用字符串表示来去重
                        item_str = str(item)
                        if item_str not in [str(existing) for existing in unique_items]:
                            unique_items.append(item)
                    else:
                        if item not in unique_items:
                            unique_items.append(item)
                cleaned_content[key] = unique_items
            else:
                cleaned_content[key] = value
        
        return cleaned_content
    
    async def _create_document_structure(
        self, 
        content, 
        title: str, 
        document_path: str
    ) -> DocumentStructure:
        """创建文档结构"""
        # 处理OptimizedContent对象
        if hasattr(content, 'overview'):
            # 如果是OptimizedContent对象
            word_count = (
                len(content.overview) + 
                sum(len(str(item)) for item in content.key_points) +
                sum(len(str(item)) for item in content.technical_details) +
                sum(len(str(item)) for item in content.decisions) +
                sum(len(str(item)) for item in content.references) +
                sum(len(str(item)) for item in content.todo_items)
            )
            
            metadata = DocumentMetadata(
                title=title,
                created_at=datetime.now().isoformat(),
                updated_at=datetime.now().isoformat(),
                version=1,
                quality_score=getattr(content, 'quality_score', 0.8),
                word_count=word_count,
                key_points_count=len(content.key_points),
                decisions_count=len(content.decisions)
            )
            
            return DocumentStructure(
                overview=content.overview,
                key_points=content.key_points,
                technical_details=content.technical_details,
                code_blocks=content.code_blocks,
                decisions=content.decisions,
                references=content.references,
                todo_items=content.todo_items,
                metadata=metadata
            )
        else:
            # 如果是字典对象
            word_count = sum(len(str(v)) for v in content.values() if isinstance(v, (str, list)))
            
            metadata = DocumentMetadata(
                title=title,
                created_at=datetime.now().isoformat(),
                updated_at=datetime.now().isoformat(),
                version=1,
                quality_score=0.8,  # 可以根据内容质量计算
                word_count=word_count,
                key_points_count=len(content.get('key_points', [])),
                decisions_count=len(content.get('decisions', []))
            )
            
            return DocumentStructure(
                overview=content.get('overview', ''),
                key_points=content.get('key_points', []),
                technical_details=content.get('technical_details', []),
                code_blocks=content.get('code_blocks', []),
                decisions=content.get('decisions', []),
                references=content.get('references', []),
                todo_items=content.get('todo_items', []),
                metadata=metadata
            )
    
    async def save_document(self, formatted_document: str, document_path: str) -> bool:
        """保存文档"""
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(document_path), exist_ok=True)
            
            with open(document_path, 'w', encoding='utf-8') as f:
                f.write(formatted_document)
            
            logger.info(f"文档已保存到: {document_path}")
            return True
            
        except Exception as e:
            logger.error(f"保存文档失败: {e}")
            return False
    
    async def get_status(self, document_path: str) -> Dict[str, Any]:
        """获取文档状态"""
        try:
            if not os.path.exists(document_path):
                return {
                    "exists": False,
                    "message": "文档不存在"
                }
            
            stat = os.stat(document_path)
            return {
                "exists": True,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "path": document_path
            }
            
        except Exception as e:
            logger.error(f"获取文档状态失败: {e}")
            return {
                "exists": False,
                "error": str(e)
            }
    
    def get_document_path(self, title: str = "conversation") -> str:
        """获取文档路径"""
        # 清理标题，用作文件名
        safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).rstrip()
        safe_title = safe_title.replace(' ', '_')
        
        filename = f"{safe_title}.md"
        return os.path.join(self.default_document_path, filename)
