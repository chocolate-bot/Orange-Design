#!/usr/bin/env python3
"""
OpenClaw格式转换器 - 将SKILL.md转换为OpenClaw格式

OpenClaw是一个多Agent协作平台，支持skill格式化配置。

使用方法：
python openclaw-converter.py --input SKILL.md --output openclaw/orange-design.json
"""

import argparse
import json
import os
import re
from pathlib import Path


class OpenClawConverter:
    """OpenClaw格式转换器"""
    
    def __init__(self, input_file):
        self.input_file = input_file
        self.content = self._read_file()
        self.metadata = {}
        self.sections = {}
    
    def _read_file(self):
        """读取SKILL.md文件"""
        if not os.path.exists(self.input_file):
            raise FileNotFoundError(f"文件不存在: {self.input_file}")
        
        with open(self.input_file, 'r', encoding='utf-8') as f:
            return f.read()
    
    def _parse_frontmatter(self):
        """解析YAML frontmatter"""
        frontmatter_pattern = r'^---\s*\n(.*?)\n---\s*\n'
        match = re.search(frontmatter_pattern, self.content, re.DOTALL)
        
        if match:
            frontmatter = match.group(1)
            # 简单解析YAML（生产环境建议使用PyYAML）
            for line in frontmatter.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    key = key.strip()
                    value = value.strip().strip('"').strip("'")
                    # 处理列表
                    if value.startswith('[') and value.endswith(']'):
                        value = [v.strip() for v in value[1:-1].split(',')]
                    self.metadata[key] = value
            
            # 移除frontmatter
            self.content = re.sub(frontmatter_pattern, '', self.content, flags=re.DOTALL)
    
    def _parse_sections(self):
        """解析主要内容章节"""
        # 按标题分割
        sections = re.split(r'\n##\s+', self.content)
        
        for i, section in enumerate(sections):
            if i == 0:
                continue  # 跳过第一个空章节
            
            lines = section.split('\n')
            title = lines[0].strip()
            content = '\n'.join(lines[1:]).strip()
            
            self.sections[title] = content
    
    def convert_to_openclaw(self):
        """转换为OpenClaw格式"""
        self._parse_frontmatter()
        self._parse_sections()
        
        openclaw_format = {
            "skill": {
                "name": self.metadata.get("name", "unnamed-skill"),
                "description": self.metadata.get("description", ""),
                "version": self.metadata.get("version", "1.0.0"),
                "category": self.metadata.get("category", "general"),
                "author": self.metadata.get("author", "Orange"),
                "license": self.metadata.get("license", "MIT"),
                "platforms": self.metadata.get("platforms", ["linux", "macos", "windows"]),
                "tags": self.metadata.get("tags", []),
                "content": {
                    "metadata": self.metadata,
                    "sections": self.sections
                }
            }
        }
        
        return openclaw_format
    
    def save_openclaw(self, output_file):
        """保存OpenClaw格式文件"""
        openclaw_data = self.convert_to_openclaw()
        
        # 创建输出目录
        os.makedirs(os.path.dirname(output_file) if os.path.dirname(output_file) else ".", exist_ok=True)
        
        # 保存JSON文件
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(openclaw_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ OpenClaw格式文件已生成: {output_file}")
        print(f"✅ Skill名称: {openclaw_data['skill']['name']}")
        print(f"✅ 章节数量: {len(openclaw_data['skill']['content']['sections'])}")
        
        return output_file


def main():
    parser = argparse.ArgumentParser(
        description="OpenClaw格式转换器 - 将SKILL.md转换为OpenClaw格式",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法：
  # 转换单个文件
  python openclaw-converter.py --input SKILL.md --output openclaw/orange-design.json
  
  # 批量转换
  python openclaw-converter.py --input-dir skills/ --output-dir openclaw/
        """
    )
    
    parser.add_argument(
        "--input",
        required=True,
        help="输入的SKILL.md文件"
    )
    
    parser.add_argument(
        "--output",
        default="openclaw/skill.json",
        help="输出的OpenClaw JSON文件"
    )
    
    args = parser.parse_args()
    
    # 创建转换器
    converter = OpenClawConverter(args.input)
    
    # 执行转换
    converter.save_openclaw(args.output)


if __name__ == "__main__":
    main()
