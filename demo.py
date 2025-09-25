#!/usr/bin/env python3
"""
对话整理MCP工具演示脚本
"""

import asyncio
import os
import tempfile
import shutil
from datetime import datetime

from conversation_parser import ConversationParser
from ai_processor import AIProcessor
from document_manager import DocumentManager
from formatter import MarkdownFormatter
from config import Config

async def demo_conversation_organizer():
    """演示对话整理工具"""
    print("🚀 对话整理MCP工具演示")
    print("=" * 50)
    
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()
    print(f"📁 创建临时目录: {temp_dir}")
    
    try:
        # 初始化组件
        print("🔧 初始化组件...")
        parser = ConversationParser()
        ai_processor = AIProcessor()
        document_manager = DocumentManager()
        formatter = MarkdownFormatter()
        config = Config()
        
        # 设置临时目录
        document_manager.default_document_path = temp_dir
        config.set_document_path(temp_dir)
        config.set_document_title("演示对话整理")
        
        # 模拟对话数据
        print("💬 模拟对话数据...")
        conversation = [
            {
                "role": "user", 
                "content": "我想做一个MCP工具，用于整理对话内容，能够自动将对话整理成结构化文档。"
            },
            {
                "role": "assistant", 
                "content": "这是一个很好的想法！MCP工具需要实现以下核心功能：\n1. 对话内容解析和分类\n2. 关键信息提取\n3. 文档结构优化\n4. 支持Markdown格式输出\n\n技术实现方面，建议使用Python开发，集成AI能力来优化内容整理质量。"
            },
            {
                "role": "user", 
                "content": "关于触发时机，我希望支持自动触发和手动触发两种模式。自动触发在对话观点结束时触发，手动触发通过关键词如'整理对话'来触发。"
            },
            {
                "role": "assistant", 
                "content": "明白了！触发机制设计如下：\n\n**自动触发**：\n- 对话观点结束时自动触发\n- 无法确定时每轮对话结束后触发\n\n**手动触发**：\n- 识别'整理对话'、'整理'、'总结'等关键词\n- 支持中英文关键词识别\n\n这样的设计既保证了自动化，又给了用户主动控制的能力。"
            },
            {
                "role": "user", 
                "content": "关于文档结构，我希望整理后的文档包含关键决策点、整体思路梳理，最终呈现类似公众号文章的结构，有整体有局部，条理清晰。"
            },
            {
                "role": "assistant", 
                "content": "文档结构设计如下：\n\n```markdown\n# [主题名称]\n\n## 概述\n- 项目背景\n- 核心目标\n- 主要价值\n\n## 对话关键点\n- 关键点1：[具体内容]\n- 关键点2：[具体内容]\n\n## 详细思路\n### 整体架构\n[整体思路描述]\n\n### 技术实现\n[技术细节说明，包含代码块]\n\n### 功能模块\n[功能点详细说明]\n\n## 参考资料\n- 文档中涉及的相关链接\n- 重要信息\n\n## 待办事项\n- [ ] 任务1\n- [ ] 任务2\n```\n\n这样的结构既保持了逻辑性，又便于阅读和理解。"
            },
            {
                "role": "user", 
                "content": "整理对话"
            }
        ]
        
        print(f"📝 对话包含 {len(conversation)} 条消息")
        
        # 步骤1: 解析对话
        print("\n🔍 步骤1: 解析对话内容...")
        parsed_content = parser.parse(conversation)
        print(f"✅ 解析完成")
        print(f"   - 概述长度: {len(parsed_content.overview)} 字符")
        print(f"   - 关键点数量: {len(parsed_content.key_points)}")
        print(f"   - 技术细节数量: {len(parsed_content.technical_details)}")
        print(f"   - 决策数量: {len(parsed_content.decisions)}")
        print(f"   - 代码块数量: {len(parsed_content.code_blocks)}")
        
        # 步骤2: AI优化
        print("\n🤖 步骤2: AI内容优化...")
        optimized_content = await ai_processor.optimize(parsed_content)
        print(f"✅ 优化完成")
        print(f"   - 质量分数: {optimized_content.quality_score:.2f}")
        print(f"   - 结构建议: {len(optimized_content.structure_suggestions)} 条")
        
        # 步骤3: 全局文档重构
        print("\n🔄 步骤3: 全局文档重构...")
        document_structure = await document_manager.global_reconstruct(
            optimized_content,
            os.path.join(temp_dir, "demo_conversation.md"),
            "演示对话整理文档"
        )
        print(f"✅ 重构完成")
        print(f"   - 文档标题: {document_structure.metadata.title}")
        print(f"   - 文档版本: {document_structure.metadata.version}")
        print(f"   - 字数统计: {document_structure.metadata.word_count}")
        
        # 步骤4: 格式化输出
        print("\n📄 步骤4: Markdown格式化...")
        formatted_document = formatter.format(document_structure)
        print(f"✅ 格式化完成")
        print(f"   - 文档长度: {len(formatted_document)} 字符")
        
        # 步骤5: 保存文档
        print("\n💾 步骤5: 保存文档...")
        save_result = await document_manager.save_document(
            formatted_document,
            os.path.join(temp_dir, "demo_conversation.md")
        )
        
        if save_result:
            print("✅ 文档保存成功")
        else:
            print("❌ 文档保存失败")
            return
        
        # 显示文档内容预览
        print("\n📖 文档内容预览:")
        print("-" * 50)
        lines = formatted_document.split('\n')
        for i, line in enumerate(lines[:20]):  # 显示前20行
            print(f"{i+1:2d}: {line}")
        if len(lines) > 20:
            print(f"... (还有 {len(lines) - 20} 行)")
        print("-" * 50)
        
        # 显示文档状态
        print("\n📊 文档状态信息:")
        status = await document_manager.get_status(os.path.join(temp_dir, "demo_conversation.md"))
        for key, value in status.items():
            print(f"   - {key}: {value}")
        
        print(f"\n🎉 演示完成！文档已保存到: {temp_dir}/demo_conversation.md")
        
    except Exception as e:
        print(f"❌ 演示过程中出现错误: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # 清理临时目录
        print(f"\n🧹 清理临时目录: {temp_dir}")
        shutil.rmtree(temp_dir, ignore_errors=True)

def demo_config():
    """演示配置功能"""
    print("\n⚙️ 配置功能演示")
    print("-" * 30)
    
    config = Config()
    
    # 显示当前配置
    print("当前配置:")
    print(f"  - 文档路径: {config.get_document_path()}")
    print(f"  - 文档标题: {config.get_document_title()}")
    print(f"  - 自动整理: {config.is_auto_organize_enabled()}")
    print(f"  - 质量阈值: {config.get_quality_threshold()}")
    print(f"  - 最大关键点: {config.get_max_key_points()}")
    
    # 修改配置
    print("\n修改配置...")
    config.set_document_path("/tmp/test_documents")
    config.set_document_title("测试文档")
    config.set_quality_threshold(0.8)
    
    print("修改后的配置:")
    print(f"  - 文档路径: {config.get_document_path()}")
    print(f"  - 文档标题: {config.get_document_title()}")
    print(f"  - 质量阈值: {config.get_quality_threshold()}")
    
    # 验证配置
    print(f"\n配置验证: {'✅ 通过' if config.validate_config() else '❌ 失败'}")

def demo_parser():
    """演示解析器功能"""
    print("\n🔍 解析器功能演示")
    print("-" * 30)
    
    parser = ConversationParser()
    
    # 测试对话结束检测
    test_conversations = [
        [{"role": "user", "content": "谢谢，我明白了"}],
        [{"role": "user", "content": "好的，清楚了"}],
        [{"role": "user", "content": "整理对话"}],
        [{"role": "user", "content": "继续讨论"}]
    ]
    
    for i, conv in enumerate(test_conversations):
        should_organize = parser.should_trigger_organize(conv)
        print(f"对话 {i+1}: {'✅ 应该整理' if should_organize else '❌ 不需要整理'}")

async def main():
    """主函数"""
    print("🎯 对话整理MCP工具完整演示")
    print("=" * 60)
    
    # 演示配置功能
    demo_config()
    
    # 演示解析器功能
    demo_parser()
    
    # 演示完整工作流程
    await demo_conversation_organizer()
    
    print("\n✨ 所有演示完成！")

if __name__ == "__main__":
    asyncio.run(main())

