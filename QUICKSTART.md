# 快速开始指南

## 5分钟上手Orange Design

### 步骤1: 克隆项目

```bash
git clone https://github.com/your-username/Orange-Design.git
cd Orange-Design
```

### 步骤2: 安装依赖（可选）

如果你想使用工具脚本：

```bash
pip install -r requirements.txt
```

### 步骤3: 在Hermes Agent中使用

```bash
# 复制skill到Hermes环境
cp -r . ~/.hermes/skills/design-principles-mastery

# 在Hermes中使用
你：用design-principles-mastery skill帮我设计一个个人介绍页面

Hermes：[应用设计原则创建页面]
```

### 步骤4: 在Claude Code中使用

```bash
# 复制SKILL.md到你的项目
cp SKILL.md ~/Documents/your-project/DESIGN_GUIDE.md

# 在Claude Code中引用
你：帮我创建一个落地页，参考DESIGN_GUIDE.md中的设计原则

Claude Code：[应用设计原则创建页面]
```

### 步骤5: 使用AI生图工具

```bash
# 生成单张图片
python tools/ai-image-generator.py \
  --provider minimax \
  --prompt "现代暖色风格抽象图像" \
  --aspect-ratio 16:9 \
  --output concept.jpg

# 批量生成
python tools/ai-image-generator.py \
  --provider minimax \
  --batch references/ai-image-prompts.md \
  --output-dir assets/images/
```

---

## 10分钟深入学习

### 1. 阅读11大核心设计原则

打开 `SKILL.md`，阅读"11大核心设计原则"章节。

**快速检验**：
- [ ] 平衡 - 稳定性
- [ ] 统一 - 和谐关系
- [ ] 对比 - 视觉层次
- [ ] 强调 - 吸引注意
- [ ] 重复 - 一致性
- [ ] 图案 - 多元素重复
- [ ] 韵律 - 有组织运动
- [ ] 运动 - 眼睛路径
- [ ] 比例 - 信息层次
- [ ] 和谐 - 内聚力
- [ ] 多样性 - 对比张力

### 2. 理解Movement & Flow

阅读"运动与流动系统"章节，理解6个层次：
1. 视觉引导
2. 层次流动
3. 多重流动
4. 暗示运动
5. 流动中断
6. 时间流动（**最重要**）

### 3. 掌握LIFT系统

阅读"LIFT系统"章节，理解四个维度：
- **L**everage Points（杠杆点）- 视觉焦点
- **I**nternal Rhythm（内部节奏）- 眼睛编排
- **F**riction & Flow（摩擦力与流动）- 平衡紧张感
- **T**ransferability（可转移性）- 跨格式平台

### 4. 学习AI时代设计师心理技巧

阅读"AI时代设计师心理技巧"章节：
1. 打破模板完美
2. Why Before What
3. 预测性共情
4. 记忆编码

**核心记忆句**：
> "AI生成图像，人类决定意义"

### 5. 查看实战案例

打开 `examples/` 目录，查看4个不同风格的Orange介绍页面：
- `orange-persona.html` - 现代暖色风格
- `orange-persona-minimal.html` - 极简主义风格
- `orange-persona-brutalism.html` - Brutalism风格
- `orange-persona-organic.html` - 有机手工风格

**关键洞察**：
> 相同的设计原则可以创造完全不同的风格。设计原则 ≠ 固定风格。

---

## 30分钟实战练习

### 练习1: 解码设计

选择一个你喜欢的网站或设计，识别它使用了哪些设计原则。

**工具辅助**：
```bash
python tools/design-review.py \
  --file examples/orange-persona.html \
  --principles all
```

### 练习2: 单一原则练习

创造一个设计，只强调一个原则（例如：平衡）。

**检验方法**：
- 平衡：中心线测试
- 统一：所有元素是否belong together？
- 对比：识别最突出的3个元素

### 练习3: AI生图实战

为"创新"这个概念生成一张图片。

**步骤**：
1. 明确"为什么"：为什么用这张图片？
2. 描述风格：现代科技风格、蓝色紫色渐变
3. 指定调色板：#7BCBFF, #6FD8C7（使用真实token）
4. 描述情感目标：充满活力和未来感

**生成命令**：
```bash
python tools/ai-image-generator.py \
  --provider minimax \
  --prompt "创新概念的抽象视觉表达。现代科技风格，蓝色和紫色渐变（#7BCBFF, #6FD8C7），充满活力和未来感，高清晰度" \
  --aspect-ratio 16:9 \
  --output innovation.jpg
```

### 练习4: 风格变换

使用相同的图片，创造2种不同风格。

**方法**：
- 保持图片内容不变
- 改变CSS样式（颜色、字体、布局）
- 创造完全不同的视觉体验

### 练习5: Why Before What

选择一个你之前做过的设计，问自己：
1. 为什么用这张图片？
2. 为什么放在这个位置？
3. 为什么是这个风格？

如果你不能清楚地回答任何一个问题，这就是需要改进的地方。

---

## 常见问题

### Q1: 我不是设计师，这套系统适合我吗？

**A**: 完全适合！这套系统的设计目标就是让每个AI Agent都能成为优秀设计师。它提供了：
- 系统化的思考框架
- 明确的检验方法
- 实战案例和工具

### Q2: 我需要安装所有工具吗？

**A**: 不需要。核心是 `SKILL.md`，其他都是辅助工具：
- AI生图工具（可选）：如果你需要生成图片
- 设计审查工具（可选）：如果你想分析现有设计
- OpenClaw转换器（可选）：如果你使用OpenClaw平台

### Q3: 我可以在其他AI工具中使用吗？

**A**: 可以！这套系统设计为平台无关：
- Hermes Agent：直接作为skill使用
- Claude Code：复制SKILL.md到项目中
- OpenClaw：使用转换器转换为OpenClaw格式
- 其他AI工具：参考SKILL.md的内容

### Q4: MiniMax是最好的生图平台吗？

**A**: 不一定。这套系统支持多个平台：
- **MiniMax**：推荐，免费额度大，质量好
- **OpenAI DALL·E**：质量最高，但需要API key
- **FLUX**：新兴平台，质量不错
- **Stable Diffusion**：本地部署，完全私有

选择取决于你的需求和预算。

### Q5: 为什么强调"Why Before What"？

**A**: 因为这是区分真正设计师和"只是按按钮"的分界线。

- ❌ "这张图片看起来很酷，所以放在这里"
- ✅ "这张图片最能传递这个内容的核心意义"

在AI时代，AI可以生成无限的高质量图片，但只有人类能决定图片的意义、用途和情感影响。

---

## 下一步

1. **深入学习**：阅读完整的 `SKILL.md`
2. **实战练习**：完成30分钟实战练习
3. **查看案例**：研究 `examples/` 中的4个风格变体
4. **使用工具**：尝试AI生图和设计审查工具
5. **贡献回来**：如果你有好的案例或改进，欢迎提交PR

---

**记住**：
> "设计原则是创造成功的工具——一旦理解，就能有目的地打破它们。"

> "AI生成图像，人类决定意义。"

**开始你的设计之旅吧！** 🎨
