#!/usr/bin/env python3
"""
Talk2Doc MCP 工具测试文件
"""

import pytest
import asyncio
import tempfile
import os
from unittest.mock import Mock, patch

from conversation_parser import ConversationParser, ParsedContent
from ai_processor import AIProcessor, OptimizedContent
from document_manager import DocumentManager, DocumentStructure, DocumentMetadata
from formatter import MarkdownFormatter
from config import Config

class TestConversationParser:
    """测试对话解析器"""
    
    def setup_method(self):
        self.parser = ConversationParser()
    
    def test_parse_conversation(self):
        """测试对话解析"""
        conversation = [
            {"role": "user", "content": "我想做一个MCP工具"},
            {"role": "assistant", "content": "好的，MCP工具需要实现以下功能..."}
        ]
        
        result = self.parser.parse(conversation)
        
        assert isinstance(result, ParsedContent)
        assert result.overview is not None
        assert isinstance(result.key_points, list)
        assert isinstance(result.technical_details, list)
    
    def test_detect_conversation_end(self):
        """测试对话结束检测"""
        conversation = [
            {"role": "user", "content": "谢谢，我明白了"},
            {"role": "assistant", "content": "好的，不客气"}
        ]
        
        assert self.parser.detect_conversation_end(conversation) == True
    
    def test_should_trigger_organize(self):
        """测试整理触发判断"""
        conversation = [
            {"role": "user", "content": "整理对话"}
        ]
        
        assert self.parser.should_trigger_organize(conversation) == True

class TestAIProcessor:
    """测试AI处理器"""
    
    def setup_method(self):
        self.processor = AIProcessor()
    
    @pytest.mark.asyncio
    async def test_optimize_content(self):
        """测试内容优化"""
        parsed_content = ParsedContent(
            overview="测试概述",
            key_points=["关键点1", "关键点2"],
            technical_details=["技术细节1"],
            code_blocks=[],
            decisions=["决策1"],
            references=[],
            todo_items=[],
            raw_conversation=[]
        )
        
        result = await self.processor.optimize(parsed_content)
        
        assert isinstance(result, OptimizedContent)
        assert result.overview is not None
        assert len(result.key_points) > 0
    
    def test_calculate_similarity(self):
        """测试相似度计算"""
        text1 = "这是一个测试文本"
        text2 = "这是另一个测试文本"
        
        similarity = self.processor._calculate_similarity(text1, text2)
        
        assert 0 <= similarity <= 1

class TestDocumentManager:
    """测试文档管理器"""
    
    def setup_method(self):
        self.manager = DocumentManager()
        self.temp_dir = tempfile.mkdtemp()
        self.manager.default_document_path = self.temp_dir
    
    def teardown_method(self):
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    @pytest.mark.asyncio
    async def test_global_reconstruct(self):
        """测试全局文档重构"""
        from ai_processor import OptimizedContent
        
        optimized_content = OptimizedContent(
            overview="测试概述",
            key_points=["关键点1"],
            technical_details=["技术细节1"],
            code_blocks=[],
            decisions=["决策1"],
            references=[],
            todo_items=[],
            structure_suggestions=[],
            quality_score=0.8
        )
        
        result = await self.manager.global_reconstruct(
            optimized_content, 
            os.path.join(self.temp_dir, "test.md"),
            "测试文档"
        )
        
        assert isinstance(result, DocumentStructure)
        assert result.metadata.title == "测试文档"
    
    @pytest.mark.asyncio
    async def test_save_document(self):
        """测试文档保存"""
        test_content = "# 测试文档\n\n这是测试内容"
        test_path = os.path.join(self.temp_dir, "test_save.md")
        
        result = await self.manager.save_document(test_content, test_path)
        
        assert result == True
        assert os.path.exists(test_path)
        
        with open(test_path, 'r', encoding='utf-8') as f:
            content = f.read()
        assert content == test_content

class TestMarkdownFormatter:
    """测试Markdown格式化器"""
    
    def setup_method(self):
        self.formatter = MarkdownFormatter()
    
    def test_format_document(self):
        """测试文档格式化"""
        from document_manager import DocumentStructure, DocumentMetadata
        
        metadata = DocumentMetadata(
            title="测试文档",
            created_at="2024-01-01T00:00:00",
            updated_at="2024-01-01T00:00:00",
            version=1,
            quality_score=0.8,
            word_count=100,
            key_points_count=3,
            decisions_count=2
        )
        
        document = DocumentStructure(
            overview="测试概述",
            key_points=["关键点1", "关键点2"],
            technical_details=["技术细节1"],
            code_blocks=[],
            decisions=["决策1"],
            references=[],
            todo_items=[],
            metadata=metadata
        )
        
        result = self.formatter.format(document)
        
        assert isinstance(result, str)
        assert "# 测试文档" in result
        assert "## 概述" in result
        assert "## 对话关键点" in result
    
    def test_format_code_block(self):
        """测试代码块格式化"""
        code = "print('Hello, World!')"
        language = "python"
        
        result = self.formatter.format_code_block(code, language)
        
        expected = f"```{language}\n{code}\n```"
        assert result == expected

class TestConfig:
    """测试配置管理"""
    
    def setup_method(self):
        self.config = Config()
    
    def test_get_set_config(self):
        """测试配置获取和设置"""
        self.config.set("test_key", "test_value")
        assert self.config.get("test_key") == "test_value"
    
    def test_document_path_config(self):
        """测试文档路径配置"""
        test_path = "/test/path"
        self.config.set_document_path(test_path)
        assert self.config.get_document_path() == test_path
    
    def test_document_title_config(self):
        """测试文档标题配置"""
        test_title = "测试标题"
        self.config.set_document_title(test_title)
        assert self.config.get_document_title() == test_title

class TestIntegration:
    """集成测试"""
    
    @pytest.mark.asyncio
    async def test_full_workflow(self):
        """测试完整工作流程"""
        # 创建临时目录
        temp_dir = tempfile.mkdtemp()
        
        try:
            # 初始化组件
            parser = ConversationParser()
            ai_processor = AIProcessor()
            document_manager = DocumentManager()
            formatter = MarkdownFormatter()
            
            # 设置临时目录
            document_manager.default_document_path = temp_dir
            
            # 模拟对话
            conversation = [
                {"role": "user", "content": "我想做一个MCP工具来整理对话"},
                {"role": "assistant", "content": "好的，MCP工具需要实现以下功能：1. 对话解析 2. 内容整理 3. 文档生成"}
            ]
            
            # 解析对话
            parsed_content = parser.parse(conversation)
            assert parsed_content is not None
            
            # AI优化
            optimized_content = await ai_processor.optimize(parsed_content)
            assert optimized_content is not None
            
            # 全局文档重构
            document_structure = await document_manager.global_reconstruct(
                optimized_content,
                os.path.join(temp_dir, "test_integration.md"),
                "集成测试文档"
            )
            assert document_structure is not None
            
            # 格式化文档
            formatted_document = formatter.format(document_structure)
            assert formatted_document is not None
            assert len(formatted_document) > 0
            
            # 保存文档
            save_result = await document_manager.save_document(
                formatted_document,
                os.path.join(temp_dir, "test_integration.md")
            )
            assert save_result == True
            
        finally:
            import shutil
            shutil.rmtree(temp_dir, ignore_errors=True)

if __name__ == "__main__":
    # 运行测试
    pytest.main([__file__, "-v"])

