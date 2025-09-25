#!/usr/bin/env python3
"""
AI内容处理器
负责使用AI能力优化内容整理质量
"""

import logging
from typing import Dict, List, Any, Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class OptimizedContent:
    """优化后的内容"""
    overview: str
    key_points: List[str]
    technical_details: List[str]
    code_blocks: List[Dict[str, str]]
    decisions: List[str]
    references: List[str]
    todo_items: List[str]
    structure_suggestions: List[str]
    quality_score: float

class AIProcessor:
    """AI内容处理器"""
    
    def __init__(self):
        self.quality_threshold = 0.7
        self.max_key_points = 10
        self.max_technical_details = 15
        self.max_decisions = 8
    
    async def optimize(self, parsed_content) -> OptimizedContent:
        """优化解析后的内容"""
        try:
            # 优化概述
            optimized_overview = await self._optimize_overview(parsed_content.overview)
            
            # 优化关键点
            optimized_key_points = await self._optimize_key_points(parsed_content.key_points)
            
            # 优化技术细节
            optimized_technical_details = await self._optimize_technical_details(
                parsed_content.technical_details
            )
            
            # 优化决策点
            optimized_decisions = await self._optimize_decisions(parsed_content.decisions)
            
            # 优化待办事项
            optimized_todo_items = await self._optimize_todo_items(parsed_content.todo_items)
            
            # 生成结构建议
            structure_suggestions = await self._generate_structure_suggestions(parsed_content)
            
            # 计算质量分数
            quality_score = await self._calculate_quality_score(parsed_content)
            
            return OptimizedContent(
                overview=optimized_overview,
                key_points=optimized_key_points,
                technical_details=optimized_technical_details,
                code_blocks=parsed_content.code_blocks,  # 代码块不需要优化
                decisions=optimized_decisions,
                references=parsed_content.references,  # 参考资料不需要优化
                todo_items=optimized_todo_items,
                structure_suggestions=structure_suggestions,
                quality_score=quality_score
            )
            
        except Exception as e:
            logger.error(f"AI优化失败: {e}")
            # 返回原始内容
            return OptimizedContent(
                overview=parsed_content.overview,
                key_points=parsed_content.key_points,
                technical_details=parsed_content.technical_details,
                code_blocks=parsed_content.code_blocks,
                decisions=parsed_content.decisions,
                references=parsed_content.references,
                todo_items=parsed_content.todo_items,
                structure_suggestions=[],
                quality_score=0.5
            )
    
    async def _optimize_overview(self, overview: str) -> str:
        """优化概述"""
        if not overview:
            return "暂无概述内容"
        
        # 简单的优化逻辑
        if len(overview) < 50:
            return overview + "（需要更多详细信息）"
        
        return overview
    
    async def _optimize_key_points(self, key_points: List[str]) -> List[str]:
        """优化关键点"""
        if not key_points:
            return ["暂无关键点"]
        
        # 去重和排序
        unique_points = list(set(key_points))
        
        # 按长度排序，优先保留较长的关键点
        unique_points.sort(key=len, reverse=True)
        
        return unique_points[:self.max_key_points]
    
    async def _optimize_technical_details(self, technical_details: List[str]) -> List[str]:
        """优化技术细节"""
        if not technical_details:
            return ["暂无技术细节"]
        
        # 去重和排序
        unique_details = list(set(technical_details))
        
        # 按长度排序，优先保留较长的技术细节
        unique_details.sort(key=len, reverse=True)
        
        return unique_details[:self.max_technical_details]
    
    async def _optimize_decisions(self, decisions: List[str]) -> List[str]:
        """优化决策点"""
        if not decisions:
            return ["暂无决策记录"]
        
        # 去重和排序
        unique_decisions = list(set(decisions))
        
        # 按长度排序，优先保留较长的决策
        unique_decisions.sort(key=len, reverse=True)
        
        return unique_decisions[:self.max_decisions]
    
    async def _optimize_todo_items(self, todo_items: List[str]) -> List[str]:
        """优化待办事项"""
        if not todo_items:
            return []
        
        # 去重和排序
        unique_todos = list(set(todo_items))
        
        # 按长度排序，优先保留较长的待办事项
        unique_todos.sort(key=len, reverse=True)
        
        return unique_todos[:5]  # 限制待办事项数量
    
    async def _generate_structure_suggestions(self, parsed_content) -> List[str]:
        """生成结构建议"""
        suggestions = []
        
        # 检查概述质量
        if not parsed_content.overview or len(parsed_content.overview) < 30:
            suggestions.append("建议补充更详细的概述信息")
        
        # 检查关键点数量
        if len(parsed_content.key_points) < 3:
            suggestions.append("建议增加更多关键点")
        
        # 检查技术细节
        if len(parsed_content.technical_details) < 5:
            suggestions.append("建议补充更多技术细节")
        
        # 检查决策记录
        if len(parsed_content.decisions) < 2:
            suggestions.append("建议记录更多决策过程")
        
        return suggestions
    
    async def _calculate_quality_score(self, parsed_content) -> float:
        """计算内容质量分数"""
        score = 0.0
        total_weight = 0.0
        
        # 概述质量 (权重: 0.3)
        if parsed_content.overview and len(parsed_content.overview) > 30:
            score += 0.3
        total_weight += 0.3
        
        # 关键点质量 (权重: 0.25)
        if len(parsed_content.key_points) >= 3:
            score += 0.25
        total_weight += 0.25
        
        # 技术细节质量 (权重: 0.2)
        if len(parsed_content.technical_details) >= 5:
            score += 0.2
        total_weight += 0.2
        
        # 决策记录质量 (权重: 0.15)
        if len(parsed_content.decisions) >= 2:
            score += 0.15
        total_weight += 0.15
        
        # 代码块质量 (权重: 0.1)
        if parsed_content.code_blocks:
            score += 0.1
        total_weight += 0.1
        
        return score / total_weight if total_weight > 0 else 0.0
    
    async def enhance_with_ai(self, content: str, context: str = "") -> str:
        """使用AI增强内容"""
        # 这里可以集成实际的AI模型
        # 目前使用简单的文本处理
        enhanced_content = content
        
        # 添加上下文信息
        if context:
            enhanced_content = f"{context}\n\n{enhanced_content}"
        
        return enhanced_content
    
    async def merge_similar_content(self, content_list: List[str]) -> List[str]:
        """合并相似内容"""
        if not content_list:
            return []
        
        merged_content = []
        used_indices = set()
        
        for i, content1 in enumerate(content_list):
            if i in used_indices:
                continue
            
            similar_items = [content1]
            
            for j, content2 in enumerate(content_list[i+1:], i+1):
                if j in used_indices:
                    continue
                
                # 简单的相似度检测
                if self._calculate_similarity(content1, content2) > 0.7:
                    similar_items.append(content2)
                    used_indices.add(j)
            
            # 合并相似内容
            if len(similar_items) > 1:
                merged_item = self._merge_items(similar_items)
                merged_content.append(merged_item)
            else:
                merged_content.append(content1)
            
            used_indices.add(i)
        
        return merged_content
    
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """计算文本相似度"""
        if not text1 or not text2:
            return 0.0
        
        # 简单的词汇重叠相似度
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        
        if not words1 or not words2:
            return 0.0
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union) if union else 0.0
    
    def _merge_items(self, items: List[str]) -> str:
        """合并相似项目"""
        if not items:
            return ""
        
        if len(items) == 1:
            return items[0]
        
        # 选择最长的项目作为基础
        base_item = max(items, key=len)
        
        # 添加其他项目的独特信息
        merged_item = base_item
        for item in items:
            if item != base_item and len(item) > 10:
                # 简单的合并逻辑
                merged_item += f"；{item}"
        
        return merged_item

