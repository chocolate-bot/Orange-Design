#!/usr/bin/env python3
"""
设计审查工具 - 基于设计原则分析HTML/CSS文件

使用方法：
# 审查单个文件
python design-review.py --file examples/orange-persona.html --principles all

# 生成报告
python design-review.py --file examples/orange-persona.html --report output/design-report.md

# 检查特定原则
python design-review.py --file examples/orange-persona.html --principles balance,contrast,emphasis
"""

import argparse
import os
import re
from pathlib import Path
from bs4 import BeautifulSoup


class DesignReviewTool:
    """设计审查工具类"""
    
    # 设计原则定义
    PRINCIPLES = {
        "balance": {
            "name": "平衡 (Balance)",
            "description": "创造设计中的稳定性",
            "checks": [
                "检查左右两侧视觉重量是否相等",
                "检查是否使用居中对齐或网格系统",
                "检查是否有明显的不平衡感"
            ]
        },
        "unity": {
            "name": "统一 (Unity)",
            "description": "所有元素创造的和谐关系",
            "checks": [
                "检查是否使用一致的色彩调色板",
                "检查是否使用一致的字体家族",
                "检查元素间是否有自然的关联"
            ]
        },
        "contrast": {
            "name": "对比 (Contrast)",
            "description": "设计元素之间的差异程度",
            "checks": [
                "检查是否有清晰的视觉层次",
                "检查颜色对比是否足够",
                "检查大小对比是否明显"
            ]
        },
        "emphasis": {
            "name": "强调 (Emphasis)",
            "description": "吸引观众注意力到特定元素",
            "checks": [
                "检查是否有明确的焦点",
                "检查是否有CTA按钮或重点元素",
                "检查第一个吸引注意的元素"
            ]
        },
        "repetition": {
            "name": "重复 (Repetition)",
            "description": "重复相同元素创造一致性",
            "checks": [
                "检查是否有重复的形状或图形",
                "检查是否有重复的样式模式",
                "检查品牌元素是否重复出现"
            ]
        },
        "proportion": {
            "name": "比例 (Proportion)",
            "description": "设计元素相互关联时的统一感",
            "checks": [
                "检查是否有清晰的信息层次",
                "检查标题/副标题/正文的大小关系",
                "检查是否有主次之分"
            ]
        },
        "movement": {
            "name": "运动 (Movement)",
            "description": "眼睛在设计构图中移动的路径",
            "checks": [
                "检查是否有清晰的视觉路径",
                "检查是否引导眼睛到重要元素",
                "检查是否使用方向性线索"
            ]
        }
    }
    
    def __init__(self, filepath):
        self.filepath = filepath
        self.content = self._read_file()
        self.soup = None
        self.css_variables = {}
        self.issues = []
        self.suggestions = []
        
    def _read_file(self):
        """读取HTML文件"""
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"文件不存在: {self.filepath}")
        
        with open(self.filepath, 'r', encoding='utf-8') as f:
            return f.read()
    
    def _parse_html(self):
        """解析HTML"""
        self.soup = BeautifulSoup(self.content, 'html.parser')
    
    def _extract_css_variables(self):
        """提取CSS变量"""
        # 提取:root中的CSS变量
        root_pattern = r':root\s*{([^}]+)}'
        matches = re.findall(root_pattern, self.content)
        
        for match in matches:
            var_pattern = r'--([\w-]+):\s*([^;]+);'
            vars = re.findall(var_pattern, match)
            for var_name, var_value in vars:
                self.css_variables[var_name] = var_value.strip()
    
    def check_balance(self):
        """检查平衡原则"""
        findings = []
        
        if not self.soup:
            self._parse_html()
        
        # 检查是否有居中对齐
        center_elements = self.soup.find_all(style=re.compile(r'text-align:\s*center'))
        if center_elements:
            findings.append("✅ 使用了居中对齐，有助于平衡")
        
        # 检查是否有网格系统
        if "grid" in self.content.lower():
            findings.append("✅ 使用了网格系统，有助于结构平衡")
        
        # 检查左右是否有明显的不平衡
        if "float: left" in self.content or "float: right" in self.content:
            findings.append("⚠️  使用了浮动布局，注意检查左右平衡")
        
        return findings
    
    def check_unity(self):
        """检查统一原则"""
        findings = []
        
        # 检查CSS变量
        if self.css_variables:
            findings.append(f"✅ 定义了{len(self.css_variables)}个CSS变量，有助于统一")
            
            # 检查是否有色彩调色板
            color_vars = [k for k in self.css_variables.keys() if 'color' in k]
            if color_vars:
                findings.append(f"✅ 定义了{len(color_vars)}个颜色变量")
        else:
            findings.append("⚠️  未找到CSS变量，建议使用CSS变量增强统一性")
        
        # 检查字体家族
        if "font-family" in self.content:
            findings.append("✅ 使用了font-family，有助于字体统一")
        
        return findings
    
    def check_contrast(self):
        """检查对比原则"""
        findings = []
        
        # 检查是否有不同大小的标题
        h1 = self.soup.find_all('h1') if self.soup else []
        h2 = self.soup.find_all('h2') if self.soup else []
        h3 = self.soup.find_all('h3') if self.soup else []
        
        if h1 and h2:
            findings.append("✅ 使用了多级标题，有助于层次对比")
        
        # 检查是否有颜色对比
        if "color:" in self.content or "background:" in self.content:
            findings.append("✅ 使用了颜色，有助于视觉对比")
        
        # 检查CTA按钮
        if "button" in self.content.lower() or "btn" in self.content.lower():
            findings.append("✅ 找到按钮元素，注意确保与背景有足够对比")
        
        return findings
    
    def check_emphasis(self):
        """检查强调原则"""
        findings = []
        
        if not self.soup:
            self._parse_html()
        
        # 检查是否有CTA或重点元素
        cta_keywords = ['cta', 'call-to-action', 'button', 'buy', 'subscribe', 'learn more']
        for keyword in cta_keywords:
            if keyword in self.content.lower():
                findings.append(f"✅ 找到可能的CTA元素: {keyword}")
                break
        
        # 检查是否有强调样式
        emphasis_patterns = ['font-weight:', 'transform:', 'box-shadow:', 'background:']
        found_emphasis = False
        for pattern in emphasis_patterns:
            if pattern in self.content:
                found_emphasis = True
                break
        
        if found_emphasis:
            findings.append("✅ 使用了强调样式（粗体、阴影、背景）")
        
        return findings
    
    def check_repetition(self):
        """检查重复原则"""
        findings = []
        
        # 检查是否有重复的类名
        if self.soup:
            class_counts = {}
            for element in self.soup.find_all(class_=True):
                for cls in element['class']:
                    class_counts[cls] = class_counts.get(cls, 0) + 1
            
            # 找出使用超过3次的类
            repeated_classes = {k: v for k, v in class_counts.items() if v > 3}
            if repeated_classes:
                findings.append(f"✅ 找到{len(repeated_classes)}个重复使用的类")
        
        return findings
    
    def check_proportion(self):
        """检查比例原则"""
        findings = []
        
        if not self.soup:
            self._parse_html()
        
        # 检查是否有标题层次
        headings = {
            'h1': len(self.soup.find_all('h1')),
            'h2': len(self.soup.find_all('h2')),
            'h3': len(self.soup.find_all('h3')),
            'h4': len(self.soup.find_all('h4')),
        }
        
        if any(headings.values()):
            findings.append(f"✅ 使用了标题层次: {headings}")
        
        # 检查是否有font-size变化
        if "font-size" in self.content:
            findings.append("✅ 使用了font-size，有助于比例控制")
        
        return findings
    
    def check_movement(self):
        """检查运动原则"""
        findings = []
        
        # 检查是否有动画或过渡
        if "transition:" in self.content or "animation:" in self.content:
            findings.append("✅ 使用了CSS动画/过渡，有助于视觉运动")
        
        # 检查是否有方向性线索
        if "arrow" in self.content.lower() or "pointer" in self.content.lower():
            findings.append("✅ 找到可能的视觉引导元素")
        
        return findings
    
    def review(self, principles="all"):
        """执行设计审查"""
        # 解析文件
        self._parse_html()
        self._extract_css_variables()
        
        # 确定要检查的原则
        if principles == "all":
            principles_to_check = self.PRINCIPLES.keys()
        else:
            principles_to_check = [p.strip() for p in principles.split(",")]
        
        # 执行检查
        results = {}
        for principle in principles_to_check:
            if principle in self.PRINCIPLES:
                check_method = getattr(self, f"check_{principle}")
                results[principle] = check_method()
        
        return results
    
    def generate_report(self, principles="all"):
        """生成设计审查报告"""
        results = self.review(principles)
        
        report_lines = []
        report_lines.append(f"# 设计审查报告: {self.filepath}")
        report_lines.append(f"\n生成时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append(f"\n---\n")
        
        for principle, findings in results.items():
            principle_info = self.PRINCIPLES[principle]
            report_lines.append(f"## {principle_info['name']}")
            report_lines.append(f"\n{principle_info['description']}")
            report_lines.append(f"\n### 检查结果:")
            
            if findings:
                for finding in findings:
                    report_lines.append(f"- {finding}")
            else:
                report_lines.append("- 无明显发现")
            
            report_lines.append(f"\n### 建议检查项:")
            for check in principle_info['checks']:
                report_lines.append(f"- {check}")
            
            report_lines.append(f"\n---\n")
        
        return "\n".join(report_lines)
    
    def save_report(self, principles="all", output_file="design-report.md"):
        """保存报告到文件"""
        report = self.generate_report(principles)
        
        os.makedirs(os.path.dirname(output_file) if os.path.dirname(output_file) else ".", exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"✅ 报告已生成: {output_file}")


def main():
    import time
    
    parser = argparse.ArgumentParser(
        description="设计审查工具 - 基于设计原则分析HTML/CSS文件",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        "--file",
        required=True,
        help="要审查的HTML文件"
    )
    
    parser.add_argument(
        "--principles",
        default="all",
        help="要检查的原则 (逗号分隔，或使用'all')"
    )
    
    parser.add_argument(
        "--report",
        help="生成报告文件"
    )
    
    args = parser.parse_args()
    
    # 创建审查工具
    reviewer = DesignReviewTool(args.file)
    
    # 执行审查
    if args.report:
        reviewer.save_report(args.principles, args.report)
    else:
        results = reviewer.review(args.principles)
        
        print(f"\n{'='*60}")
        print(f"设计审查: {args.file}")
        print(f"{'='*60}\n")
        
        for principle, findings in results.items():
            principle_info = reviewer.PRINCIPLES[principle]
            print(f"## {principle_info['name']}")
            print(f"\n{principle_info['description']}")
            print(f"\n检查结果:")
            
            if findings:
                for finding in findings:
                    print(f"  {finding}")
            else:
                print("  无明显发现")
            
            print()


if __name__ == "__main__":
    main()
