#!/usr/bin/env python3
"""
对话整理MCP工具安装脚本
"""

from setuptools import setup, find_packages
import os

# 读取README文件
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# 读取requirements文件
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="talk2doc-mcp",
    version="1.0.0",
    author="Talk2Doc Team",
    author_email="team@talk2doc.com",
    description="一个智能的对话转文档工具，专为 Cursor 等 MCP 兼容工具设计",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/talk2doc/talk2doc-mcp",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Text Processing :: Markup",
        "Topic :: Office/Business",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "pytest-cov>=4.1.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.5.0",
        ],
        "docs": [
            "sphinx>=7.1.0",
            "sphinx-rtd-theme>=1.3.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "talk2doc=main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.yaml", "*.yml", "*.md", "*.txt"],
    },
    keywords="mcp, talk2doc, conversation, document, markdown, ai, cursor",
    project_urls={
        "Bug Reports": "https://github.com/talk2doc/talk2doc-mcp/issues",
        "Source": "https://github.com/talk2doc/talk2doc-mcp",
        "Documentation": "https://talk2doc.readthedocs.io/",
    },
)

