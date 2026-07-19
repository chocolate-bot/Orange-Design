#!/usr/bin/env python3
"""
AI生图工具 - 支持多个生图平台

支持平台：
- MiniMax (mmx)
- OpenAI DALL·E
- Stable Diffusion
- FLUX (fal.ai)

使用方法：
# 生成单张图片
python ai-image-generator.py --provider minimax --prompt "现代暖色风格抽象图像" --aspect-ratio 16:9 --output concept-essence.jpg

# 批量生成
python ai-image-generator.py --batch prompts.md --output-dir assets/images/
"""

import argparse
import os
import subprocess
import json
import time
from pathlib import Path


class AIImageGenerator:
    """AI生图工具类"""
    
    def __init__(self, provider, config_file=None):
        self.provider = provider.lower()
        self.config_file = config_file or os.path.expanduser("~/.ai-image-config.json")
        self.config = self._load_config()
    
    def _load_config(self):
        """加载配置文件"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return {}
    
    def _save_config(self):
        """保存配置文件"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def generate_minimax(self, prompt, aspect_ratio="16:9", output="image_001.jpg"):
        """使用MiniMax生成图片"""
        # 支持的aspect ratio: 1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9
        valid_ratios = ["1:1", "16:9", "4:3", "3:2", "2:3", "3:4", "9:16", "21:9"]
        
        if aspect_ratio not in valid_ratios:
            print(f"警告：aspect_ratio '{aspect_ratio}' 不在支持列表中")
            print(f"支持的ratio: {', '.join(valid_ratios)}")
            aspect_ratio = "16:9"  # 默认
        
        # 构建命令
        cmd = [
            "mmx",
            "image",
            "create",
            "--prompt", prompt,
            "--aspect-ratio", aspect_ratio
        ]
        
        try:
            # 执行命令
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            # MiniMax生成的文件总是image_001.jpg，需要重命名
            generated_file = "image_001.jpg"
            if os.path.exists(generated_file):
                if output != generated_file:
                    os.rename(generated_file, output)
                print(f"✅ 图片生成成功: {output}")
                return True
            else:
                print(f"❌ 生成失败：未找到生成的文件")
                return False
                
        except subprocess.CalledProcessError as e:
            print(f"❌ MiniMax生成失败:")
            print(f"错误输出: {e.stderr}")
            return False
        except FileNotFoundError:
            print(f"❌ 未找到mmx命令，请先安装MiniMax CLI")
            return False
    
    def generate_openai(self, prompt, size="1024x576", output="image_001.jpg"):
        """使用OpenAI DALL·E生成图片"""
        # 需要OPENAI_API_KEY环境变量
        api_key = os.environ.get("OPENAI_API_KEY") or self.config.get("openai_api_key")
        
        if not api_key:
            print("❌ 未找到OPENAI_API_KEY，请设置环境变量或在配置文件中提供")
            return False
        
        try:
            from openai import OpenAI
            
            client = OpenAI(api_key=api_key)
            
            # 调用DALL·E API
            response = client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size=size,
                quality="standard",
                n=1,
            )
            
            # 下载图片
            image_url = response.data[0].url
            import requests
            img_data = requests.get(image_url).content
            
            with open(output, 'wb') as f:
                f.write(img_data)
            
            print(f"✅ 图片生成成功: {output}")
            return True
            
        except ImportError:
            print("❌ 未安装openai库，请运行: pip install openai")
            return False
        except Exception as e:
            print(f"❌ OpenAI生成失败: {e}")
            return False
    
    def generate_stable_diffusion(self, prompt, output="image_001.jpg"):
        """使用Stable Diffusion生成图片"""
        print("⚠️  Stable Diffusion支持正在开发中")
        print("提示：你可以使用本地Stable Diffusion WebUI或API")
        return False
    
    def generate_flux(self, prompt, output="image_001.jpg"):
        """使用FLUX (fal.ai)生成图片"""
        # 需要FAL_KEY环境变量
        api_key = os.environ.get("FAL_KEY") or self.config.get("fal_key")
        
        if not api_key:
            print("❌ 未找到FAL_KEY，请设置环境变量或在配置文件中提供")
            return False
        
        try:
            import fal_client
            
            # 使用fal.ai的FLUX模型
            result = fal_client.subscribe(
                "fal-ai/flux/v1.1-ultra",
                arguments={
                    "prompt": prompt,
                }
            )
            
            # 下载图片
            import requests
            img_data = requests.get(result["images"][0]["url"]).content
            
            with open(output, 'wb') as f:
                f.write(img_data)
            
            print(f"✅ 图片生成成功: {output}")
            return True
            
        except ImportError:
            print("❌ 未安装fal_client库，请运行: pip install fal-client")
            return False
        except Exception as e:
            print(f"❌ FLUX生成失败: {e}")
            return False
    
    def generate(self, prompt, aspect_ratio="16:9", size="1024x576", output="image_001.jpg"):
        """生成图片（根据provider选择对应方法）"""
        if self.provider == "minimax":
            return self.generate_minimax(prompt, aspect_ratio, output)
        elif self.provider == "openai":
            return self.generate_openai(prompt, size, output)
        elif self.provider == "stable-diffusion":
            return self.generate_stable_diffusion(prompt, output)
        elif self.provider == "flux":
            return self.generate_flux(prompt, output)
        else:
            print(f"❌ 不支持的provider: {self.provider}")
            print(f"支持的provider: minimax, openai, stable-diffusion, flux")
            return False
    
    def batch_generate(self, prompts_file, output_dir="assets/images"):
        """批量生成图片"""
        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)
        
        # 读取prompts文件
        with open(prompts_file, 'r') as f:
            lines = f.readlines()
        
        success_count = 0
        fail_count = 0
        
        for i, line in enumerate(lines):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            
            # 解析格式：filename | prompt
            if "|" in line:
                filename, prompt = line.split("|", 1)
                filename = filename.strip()
                prompt = prompt.strip()
            else:
                filename = f"image_{i+1:03d}.jpg"
                prompt = line
            
            output_path = os.path.join(output_dir, filename)
            
            print(f"\n[{i+1}] 生成: {filename}")
            print(f"Prompt: {prompt[:100]}...")
            
            if self.generate(prompt, output=output_path):
                success_count += 1
                # 避免API限流
                time.sleep(2)
            else:
                fail_count += 1
        
        print(f"\n{'='*50}")
        print(f"批量生成完成: {success_count} 成功, {fail_count} 失败")
        print(f"{'='*50}")
        
        return success_count, fail_count


def main():
    parser = argparse.ArgumentParser(
        description="AI生图工具 - 支持多个生图平台",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法：
  # MiniMax生成
  python ai-image-generator.py --provider minimax --prompt "现代暖色风格抽象图像" --aspect-ratio 16:9 --output concept.jpg
  
  # OpenAI生成
  python ai-image-generator.py --provider openai --prompt "现代暖色风格抽象图像" --size 1024x576 --output concept.jpg
  
  # 批量生成
  python ai-image-generator.py --provider minimax --batch prompts.md --output-dir assets/images/
        """
    )
    
    parser.add_argument(
        "--provider",
        choices=["minimax", "openai", "stable-diffusion", "flux"],
        default="minimax",
        help="生图平台 (默认: minimax)"
    )
    
    parser.add_argument(
        "--prompt",
        help="图片描述prompt"
    )
    
    parser.add_argument(
        "--aspect-ratio",
        default="16:9",
        help="图片比例 (MiniMax: 1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9)"
    )
    
    parser.add_argument(
        "--size",
        default="1024x576",
        help="图片尺寸 (OpenAI: 1024x1024, 1024x1792, 1792x1024)"
    )
    
    parser.add_argument(
        "--output",
        default="image_001.jpg",
        help="输出文件名"
    )
    
    parser.add_argument(
        "--batch",
        help="批量生成prompt文件 (格式: filename | prompt)"
    )
    
    parser.add_argument(
        "--output-dir",
        default="assets/images",
        help="批量生成输出目录"
    )
    
    parser.add_argument(
        "--config",
        help="配置文件路径"
    )
    
    args = parser.parse_args()
    
    # 创建生成器
    generator = AIImageGenerator(args.provider, args.config)
    
    # 执行生成
    if args.batch:
        generator.batch_generate(args.batch, args.output_dir)
    elif args.prompt:
        generator.generate(args.prompt, args.aspect_ratio, args.size, args.output)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
