#!/usr/bin/env python3
"""
配置文件
管理MCP工具的配置信息
"""

import os
import json
import logging
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)

class Config:
    """配置管理类"""
    
    def __init__(self):
        self.config_file = "conversation_organizer_config.json"
        self.config_data = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return self._get_default_config()
        except Exception as e:
            logger.error(f"加载配置文件失败: {e}")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """获取默认配置"""
        return {
            "document_path": "./documents",
            "document_title": "对话整理文档",
            "auto_organize": True,
            "manual_organize_keywords": [
                "整理对话", "整理", "总结", "梳理", "整理一下",
                "organize", "summarize", "organize conversation"
            ],
            "quality_threshold": 0.7,
            "max_key_points": 10,
            "max_technical_details": 15,
            "max_decisions": 8,
            "max_todo_items": 5,
            "log_level": "INFO",
            "enable_ai_optimization": True,
            "document_template": "default"
        }
    
    def save_config(self):
        """保存配置到文件"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config_data, f, ensure_ascii=False, indent=2)
            logger.info("配置已保存")
        except Exception as e:
            logger.error(f"保存配置失败: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值"""
        return self.config_data.get(key, default)
    
    def set(self, key: str, value: Any):
        """设置配置值"""
        self.config_data[key] = value
        self.save_config()
    
    def get_document_path(self) -> str:
        """获取文档路径"""
        return self.get("document_path", "./documents")
    
    def set_document_path(self, path: str):
        """设置文档路径"""
        self.set("document_path", path)
    
    def get_document_title(self) -> str:
        """获取文档标题"""
        return self.get("document_title", "对话整理文档")
    
    def set_document_title(self, title: str):
        """设置文档标题"""
        self.set("document_title", title)
    
    def is_auto_organize_enabled(self) -> bool:
        """是否启用自动整理"""
        return self.get("auto_organize", True)
    
    def set_auto_organize(self, enabled: bool):
        """设置自动整理"""
        self.set("auto_organize", enabled)
    
    def get_manual_organize_keywords(self) -> list:
        """获取手动整理关键词"""
        return self.get("manual_organize_keywords", [])
    
    def add_manual_organize_keyword(self, keyword: str):
        """添加手动整理关键词"""
        keywords = self.get_manual_organize_keywords()
        if keyword not in keywords:
            keywords.append(keyword)
            self.set("manual_organize_keywords", keywords)
    
    def remove_manual_organize_keyword(self, keyword: str):
        """移除手动整理关键词"""
        keywords = self.get_manual_organize_keywords()
        if keyword in keywords:
            keywords.remove(keyword)
            self.set("manual_organize_keywords", keywords)
    
    def get_quality_threshold(self) -> float:
        """获取质量阈值"""
        return self.get("quality_threshold", 0.7)
    
    def set_quality_threshold(self, threshold: float):
        """设置质量阈值"""
        self.set("quality_threshold", threshold)
    
    def get_max_key_points(self) -> int:
        """获取最大关键点数量"""
        return self.get("max_key_points", 10)
    
    def set_max_key_points(self, max_count: int):
        """设置最大关键点数量"""
        self.set("max_key_points", max_count)
    
    def get_max_technical_details(self) -> int:
        """获取最大技术细节数量"""
        return self.get("max_technical_details", 15)
    
    def set_max_technical_details(self, max_count: int):
        """设置最大技术细节数量"""
        self.set("max_technical_details", max_count)
    
    def get_max_decisions(self) -> int:
        """获取最大决策数量"""
        return self.get("max_decisions", 8)
    
    def set_max_decisions(self, max_count: int):
        """设置最大决策数量"""
        self.set("max_decisions", max_count)
    
    def get_max_todo_items(self) -> int:
        """获取最大待办事项数量"""
        return self.get("max_todo_items", 5)
    
    def set_max_todo_items(self, max_count: int):
        """设置最大待办事项数量"""
        self.set("max_todo_items", max_count)
    
    def get_log_level(self) -> str:
        """获取日志级别"""
        return self.get("log_level", "INFO")
    
    def set_log_level(self, level: str):
        """设置日志级别"""
        self.set("log_level", level)
    
    def is_ai_optimization_enabled(self) -> bool:
        """是否启用AI优化"""
        return self.get("enable_ai_optimization", True)
    
    def set_ai_optimization(self, enabled: bool):
        """设置AI优化"""
        self.set("enable_ai_optimization", enabled)
    
    def get_document_template(self) -> str:
        """获取文档模板"""
        return self.get("document_template", "default")
    
    def set_document_template(self, template: str):
        """设置文档模板"""
        self.set("document_template", template)
    
    def get_all_config(self) -> Dict[str, Any]:
        """获取所有配置"""
        return self.config_data.copy()
    
    def reset_to_default(self):
        """重置为默认配置"""
        self.config_data = self._get_default_config()
        self.save_config()
    
    def validate_config(self) -> bool:
        """验证配置"""
        try:
            # 验证必要的配置项
            required_keys = [
                "document_path", "document_title", "auto_organize",
                "quality_threshold", "log_level"
            ]
            
            for key in required_keys:
                if key not in self.config_data:
                    logger.error(f"缺少必要配置项: {key}")
                    return False
            
            # 验证数值范围
            if not 0 <= self.get_quality_threshold() <= 1:
                logger.error("质量阈值必须在0-1之间")
                return False
            
            if self.get_max_key_points() < 1:
                logger.error("最大关键点数量必须大于0")
                return False
            
            return True
            
        except Exception as e:
            logger.error(f"配置验证失败: {e}")
            return False

