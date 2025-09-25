#!/usr/bin/env python3
"""
对话内容解析器
负责解析对话内容，提取关键信息
"""

import re
import logging
from typing import Dict, List, Any, Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class ParsedContent:
    """解析后的对话内容"""
    overview: str
    key_points: List[str]
    technical_details: List[str]
    code_blocks: List[Dict[str, str]]
    decisions: List[str]
    references: List[str]
    todo_items: List[str]
    raw_conversation: List[Dict[str, str]]

class ConversationParser:
    """对话内容解析器"""
    
    def __init__(self):
        self.code_pattern = re.compile(r'```(\w+)?\n(.*?)\n```', re.DOTALL)
        self.decision_keywords = ['决定', '选择', '采用', '使用', '实现', '配置', '设置']
        self.todo_keywords = ['需要', '应该', '必须', '待办', 'TODO', 'FIXME']
        self.reference_pattern = re.compile(r'https?://[^\s]+')
    
    def parse(self, conversation_history: List[Dict[str, str]]) -> ParsedContent:
        """解析对话历史"""
        try:
            # 合并所有对话内容
            full_text = self._merge_conversation(conversation_history)
            
            # 提取各个部分
            overview = self._extract_overview(full_text)
            key_points = self._extract_key_points(full_text)
            technical_details = self._extract_technical_details(full_text)
            code_blocks = self._extract_code_blocks(full_text)
            decisions = self._extract_decisions(full_text)
            references = self._extract_references(full_text)
            todo_items = self._extract_todo_items(full_text)
            
            return ParsedContent(
                overview=overview,
                key_points=key_points,
                technical_details=technical_details,
                code_blocks=code_blocks,
                decisions=decisions,
                references=references,
                todo_items=todo_items,
                raw_conversation=conversation_history
            )
            
        except Exception as e:
            logger.error(f"对话解析失败: {e}")
            # 返回基础解析结果
            return ParsedContent(
                overview="",
                key_points=[],
                technical_details=[],
                code_blocks=[],
                decisions=[],
                references=[],
                todo_items=[],
                raw_conversation=conversation_history
            )
    
    def _merge_conversation(self, conversation_history: List[Dict[str, str]]) -> str:
        """合并对话内容"""
        merged_text = ""
        for message in conversation_history:
            role = message.get("role", "")
            content = message.get("content", "")
            merged_text += f"{role}: {content}\n\n"
        return merged_text
    
    def _extract_overview(self, text: str) -> str:
        """提取概述"""
        # 简单的概述提取逻辑
        sentences = text.split('。')
        overview_sentences = []
        
        for sentence in sentences[:3]:  # 取前3句作为概述
            if len(sentence.strip()) > 10:
                overview_sentences.append(sentence.strip())
        
        return '。'.join(overview_sentences) + '。' if overview_sentences else ""
    
    def _extract_key_points(self, text: str) -> List[str]:
        """提取关键点"""
        key_points = []
        
        # 查找包含关键信息的句子
        sentences = text.split('。')
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 20 and any(keyword in sentence for keyword in 
                ['功能', '特性', '需求', '目标', '问题', '解决方案', '架构', '设计']):
                key_points.append(sentence)
        
        return key_points[:10]  # 限制数量
    
    def _extract_technical_details(self, text: str) -> List[str]:
        """提取技术细节"""
        technical_details = []
        
        # 查找技术相关内容
        sentences = text.split('。')
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 15 and any(keyword in sentence for keyword in 
                ['技术', '实现', '代码', 'API', '接口', '算法', '架构', '系统', '数据库', '服务器']):
                technical_details.append(sentence)
        
        return technical_details[:15]  # 限制数量
    
    def _extract_code_blocks(self, text: str) -> List[Dict[str, str]]:
        """提取代码块"""
        code_blocks = []
        matches = self.code_pattern.findall(text)
        
        for match in matches:
            language = match[0] if match[0] else "text"
            code = match[1].strip()
            if code:
                code_blocks.append({
                    "language": language,
                    "code": code
                })
        
        return code_blocks
    
    def _extract_decisions(self, text: str) -> List[str]:
        """提取决策点"""
        decisions = []
        
        sentences = text.split('。')
        for sentence in sentences:
            sentence = sentence.strip()
            if any(keyword in sentence for keyword in self.decision_keywords):
                decisions.append(sentence)
        
        return decisions[:8]  # 限制数量
    
    def _extract_references(self, text: str) -> List[str]:
        """提取参考资料"""
        references = []
        matches = self.reference_pattern.findall(text)
        
        for match in matches:
            if match not in references:
                references.append(match)
        
        return references[:10]  # 限制数量
    
    def _extract_todo_items(self, text: str) -> List[str]:
        """提取待办事项"""
        todo_items = []
        
        sentences = text.split('。')
        for sentence in sentences:
            sentence = sentence.strip()
            if any(keyword in sentence for keyword in self.todo_keywords):
                todo_items.append(sentence)
        
        return todo_items[:5]  # 限制数量
    
    def detect_conversation_end(self, conversation_history: List[Dict[str, str]]) -> bool:
        """检测对话是否结束"""
        if not conversation_history:
            return False
        
        last_message = conversation_history[-1]
        content = last_message.get("content", "").lower()
        
        # 检测结束信号
        end_signals = [
            "好的", "明白了", "清楚了", "完成", "结束", "谢谢",
            "ok", "got it", "understood", "done", "finished", "thanks"
        ]
        
        return any(signal in content for signal in end_signals)
    
    def should_trigger_organize(self, conversation_history: List[Dict[str, str]]) -> bool:
        """判断是否应该触发整理"""
        # 检查对话长度
        if len(conversation_history) < 1:
            return False
        
        # 检查是否包含整理关键词
        last_message = conversation_history[-1]
        content = last_message.get("content", "").lower()
        
        organize_keywords = [
            "整理对话", "整理", "总结", "梳理", "整理一下",
            "organize", "summarize", "organize conversation"
        ]
        
        if any(keyword in content for keyword in organize_keywords):
            return True
        
        # 检查对话是否结束
        return self.detect_conversation_end(conversation_history)
