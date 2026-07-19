# Orange Design - 设计原则精通系统

> 系统化的设计原则学习与应用框架，适用于Hermes Agent、OpenClaw、Claude Code等AI编程工具

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Design Principles](https://img.shields.io/badge/Design-Principles-orange)]()
[![AI Enhanced](https://img.shields.io/badge/AI-Enhanced-blue)]()

---

## 🎯 核心价值

这套技能基于Laura Kyung的15年设计经验和Satori Graphics的AI时代设计心理学，整合了：
- **11大核心设计原则**（平衡、统一、对比、强调、重复、图案、韵律、运动、比例、和谐、多样性）
- **Movement & Flow系统**（6层次时间流动控制）
- **LIFT高级布局框架**（杠杆点、内部节奏、摩擦力与流动、可转移性）
- **AI时代设计师心理技巧**（打破模板完美、Why Before What、预测性共情、记忆编码）
- **AI生图实战指南**（MiniMax、OpenAI等API调用示例）

**核心理念**：设计原则不是限制，而是创造成功的工具。一旦理解了这些规则，你就能有目的地打破它们。

---

## 🚀 快速开始

### 在Hermes Agent中使用

1. **克隆skill到你的Hermes环境**：
```bash
cd ~/.hermes/skills/
git clone https://github.com/your-username/Orange-Design.git design-principles-mastery
```

2. **在Hermes中使用**：
```
你：用design-principles-mastery skill帮我设计一个个人介绍页面

Hermes：[加载skill并应用设计原则]
```

### 在Claude Code中使用

1. **将skill内容复制到你的项目**：
```bash
cp SKILL.md ~/Documents/your-project/DESIGN_GUIDE.md
```

2. **在Claude Code中引用**：
```
你：帮我创建一个落地页，参考DESIGN_GUIDE.md中的设计原则

Claude Code：[应用设计原则创建页面]
```

### 在OpenClaw中使用

1. **将skill转换为OpenClaw格式**：
参考 `tools/openclaw-converter.py`

2. **在OpenClaw配置中启用**：
```yaml
skills:
  - orange-design
```

---

## 📚 内容结构

```
Orange-Design/
├── README.md                    # 项目说明（本文件）
├── SKILL.md                     # 主要技能文件
├── examples/                    # 实战示例
│   ├── orange-persona.html     # Orange介绍页面（视觉增强版）
│   ├── orange-persona-minimal.html    # 极简主义风格
│   ├── orange-persona-brutalism.html  # Brutalism风格
│   └── orange-persona-organic.html    # 有机手工风格
├── references/                  # 参考文档
│   ├── ai-generated-image-systems.md  # AI生图系统详解
│   ├── movement-and-flow.md           # Movement & Flow详解
│   ├── lift-system.md                # LIFT系统详解
│   └── design-principles-deep-dive.md # 11原则深度解析
├── tools/                       # 工具脚本
│   ├── ai-image-generator.py    # AI生图工具（MiniMax/OpenAI）
│   ├── design-review.py         # 设计审查工具
│   └── openclaw-converter.py    # OpenClaw格式转换器
└── assets/                      # 资源文件
    └── orange-design-tokens.md  # Orange UI设计token
```

---

## 🎨 设计原则速查

### 11大核心设计原则

| 原则 | 定义 | 快速检验 |
|------|------|----------|
| 1. 平衡 | 创造设计中的稳定性 | 中心线测试 |
| 2. 统一 | 所有元素创造的和谐关系 | "所有元素是否belong together？" |
| 3. 对比 | 设计元素之间的差异程度 | 识别最突出的3个元素 |
| 4. 强调 | 吸引观众注意力到特定元素 | 第一个吸引你注意的元素 |
| 5. 重复 | 重复相同元素创造一致性 | 统计重复元素类型 |
| 6. 图案 | 多个设计元素的重复 | 识别背景中的重复模式 |
| 7. 韵律 | 元素的视觉节奏，带变化的重复 | 寻找元素重复的系统 |
| 8. 运动 | 眼睛在设计构图中移动的路径 | 用手指追踪眼睛移动路径 |
| 9. 比例 | 设计元素相互关联时创造的统一感 | 识别三个层次（主/次/辅） |
| 10. 和谐 | 设计构图中元素间的内聚力 | "元素是否来自同一个家族？" |
| 11. 多样性 | 创造对比和张力 | 识别"不同"但"和谐"的元素 |

### Movement & Flow（6层次）

1. **Level 1: 视觉引导** - 几何箭头、人物指向
2. **Level 2: 层次流动** - 大粗元素→中等元素→小元素
3. **Level 3: 多重流动** - 主路径+微路径
4. **Level 4: 暗示运动** - 重复+渐进缩放、模糊效果
5. **Level 5: 流动中断** - 有目的地打断视觉旅程
6. **Level 6: 时间流动** - 控制眼睛在哪里停留多久（**最重要**）

### LIFT系统

- **L - Leverage Points（杠杆点）**：设计的视觉焦点
- **I - Internal Rhythm（内部节奏）**：眼睛编排
- **F - Friction & Flow（摩擦力与流动）**：平衡紧张感和轻松感
- **T - Transferability（可转移性）**：跨格式、尺寸、平台都能工作

### AI时代设计师心理技巧

1. **打破模板完美** - "破坏"模板式的完美，赋予设计生命
2. **Why Before What** - 在每个设计选择之前先问"为什么"
3. **预测性共情** - 为观众未来感受设计，不只是现在
4. **记忆编码** - 让设计在观众滚动过去很久后仍然留在记忆中

---

## 🤖 AI生图实战

### 支持的生图平台

#### 1. MiniMax（推荐）

```bash
# 生成16:9图片
mmx image create --prompt "现代暖色风格抽象图像，代表'追求本质'。简洁几何形状，暖灰色调色板，高清晰度" --aspect-ratio 16:9

# 重命名避免覆盖
mv image_001.jpg concept-essence.jpg
```

#### 2. OpenAI DALL·E

```python
# 使用tools/ai-image-generator.py
python tools/ai-image-generator.py \
  --provider openai \
  --prompt "现代暖色风格抽象图像，代表'追求本质'" \
  --size 1024x576 \
  --output concept-essence.jpg
```

#### 3. 其他平台

- **Stable Diffusion** - 本地部署
- **Midjourney** - Discord API
- **FLUX** - fal.ai API

详细配置参考 `references/ai-generated-image-systems.md`

---

## 💡 Why Before What实战

### 错误示范 ❌

```
设计师：我用了这个图片是因为它看起来很酷
设计师：我用了这个颜色是因为我喜欢它
设计师：我用了这个字体是因为它在Dribbble上很流行
```

### 正确示范 ✅

```
设计师：我用这个图片是因为它最能传递"追求本质"的核心特质
设计师：我用这个颜色是因为它符合Orange UI的暖色调色板
设计师：我用这个字体是因为它符合"直接、有立场"的态度
```

### 图片选择三问

1. **为什么用这张图片？** → 因为它最能传递这个特质/概念
2. **为什么放在这个位置？** → 因为这是时间流动的最佳节奏
3. **为什么是这个风格？** → 因为风格选择基于内容特质

---

## 📱 可转移性验证

### 移动端优先（393px）

所有设计都应从移动端开始设计决策：
- ✅ 单列布局，内容全宽
- ✅ 图片自适应（250-400px高度）
- ✅ 文字大小可读（16px基准）
- ✅ 触摸友好的交互区域（44px最小）

### 响应式断点

- **393px** - 移动端（iPhone 14 Pro）
- **768px** - 平板（iPad）
- **1024px** - 桌面（标准显示器）
- **1440px** - 大屏（高端显示器）

### 跨平台测试

- [ ] 移动端（iOS Safari、Chrome）
- [ ] 平板（横屏、竖屏）
- [ ] 桌面（Chrome、Firefox、Safari）
- [ ] 打印版（PDF导出）

---

## 🛠️ 工具与脚本

### AI生图工具

```bash
# 生成单张图片
python tools/ai-image-generator.py \
  --provider minimax \
  --prompt "现代暖色风格抽象图像" \
  --aspect-ratio 16:9 \
  --output concept-essence.jpg

# 批量生成图片系统
python tools/ai-image-generator.py \
  --provider minimax \
  --batch references/image-prompts.md \
  --output-dir assets/images/
```

### 设计审查工具

```bash
# 审查HTML文件的设计原则应用
python tools/design-review.py \
  --file examples/orange-persona.html \
  --principles all

# 生成设计报告
python tools/design-review.py \
  --file examples/orange-persona.html \
  --report output/design-report.md
```

### OpenClaw转换器

```bash
# 将skill转换为OpenClaw格式
python tools/openclaw-converter.py \
  --input SKILL.md \
  --output openclaw/orange-design.json
```

---

## 📖 学习路径

### 初级（1-2周）

1. **阅读核心内容**：
   - SKILL.md（11大原则）
   - references/design-principles-deep-dive.md

2. **解码练习**：
   - 分析10个好设计，识别每个使用了哪些原则
   - 使用 `tools/design-review.py` 辅助分析

3. **单一原则练习**：
   - 创造一个设计，只强调一个原则
   - 验证这个原则的运用

### 中级（3-4周）

1. **深入学习**：
   - references/movement-and-flow.md
   - references/lift-system.md

2. **组合原则**：
   - 有目的地结合2-3个原则创造设计
   - 练习Movement & Flow的6层次

3. **AI生图实战**：
   - 使用 `tools/ai-image-generator.py`
   - 为概念生成视觉表达

### 高级（5-8周）

1. **AI时代心理技巧**：
   - references/ai-generated-image-systems.md
   - 练习Why Before What决策

2. **复杂项目**：
   - 在一个设计中使用7+个原则并保持清晰
   - 创建多风格演绎（相同内容，5种不同风格）

3. **可转移性测试**：
   - 测试跨格式、平台、尺寸的适应性
   - 验证设计的可转移性

---

## 🌟 特色功能

### 1. 设计原则 ≠ 固定风格

**关键洞察**：相同的设计原则可以创造完全不同的风格

**验证案例**：
- `examples/orange-persona.html` - 现代暖色风格
- `examples/orange-persona-minimal.html` - 极简主义风格
- `examples/orange-persona-brutalism.html` - Brutalism风格
- `examples/orange-persona-organic.html` - 有机手工风格

### 2. AI生图 + 人类设计意图

**核心公式**：AI生图 + 人类设计意图 + 系统化设计原则 = 最强的视觉表达

**实战验证**：
- 6张AI生成的图片（Orange介绍页面）
- 每张图片都有明确的"为什么"
- 图片与内容深度对应
- 相同图片创造不同风格

### 3. 预测性共情

**定义**：不是为观众现在感觉到的设计，而是为他们在几秒后和一天中会感觉到的设计

**这是情感预见，这是2026年设计师可以拥有的最大技能之一，也是AI目前无法触及的。**

### 4. 记忆编码

**定义**：如何让设计在观众滚动过去很久后仍然留在他们脑海中

**这是高级和低级设计师之间最大的心理差距。**

---

## 🤝 贡献指南

### 如何贡献

1. **Fork项目**
2. **创建你的分支**：`git checkout -b feature/amazing-feature`
3. **提交更改**：`git commit -m 'Add amazing feature'`
4. **推送分支**：`git push origin feature/amazing-feature`
5. **创建Pull Request**

### 贡献类型

- 📝 文档改进
- 🎨 设计示例
- 🛠️ 工具脚本
- 🐛 Bug修复
- ✨ 新功能
- 📚 教程和指南

---

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE)

---

## 🙏 致谢

### 知识来源

- **Laura Kyung** - 11大核心设计原则（Envato Tuts+）
- **Satori Graphics** - AI时代设计师心理技巧
- **Orange** - Orange UI设计系统和实战案例

### 技术支持

- **Hermes Agent** - AI编程工具
- **OpenClaw** - 多Agent协作平台
- **Claude Code** - AI代码助手
- **MiniMax** - AI生图平台

---

## 📮 联系方式

- **项目主页**：https://github.com/your-username/Orange-Design
- **问题反馈**：https://github.com/your-username/Orange-Design/issues
- **讨论区**：https://github.com/your-username/Orange-Design/discussions

---

## 🎯 记忆锚点

**核心记忆句**：
> "设计原则是创造成功的工具——一旦理解，就能有目的地打破它们。"

**11原则速记**：
1. 平衡 - 稳定性
2. 统一 - 和谐关系
3. 对比 - 视觉层次
4. 强调 - 吸引注意
5. 重复 - 一致性
6. 图案 - 多元素重复
7. 韵律 - 有组织运动
8. 运动 - 眼睛路径
9. 比例 - 信息层次
10. 和谐 - 内聚力
11. 多样性 - 对比张力

**编辑三问**：
1. 缺少了什么？
2. 每个元素的功能是什么？
3. 哪个原则缺失了？

**AI生图核心句**：
> "AI生成图像，人类决定意义"

**Why Before What三问**：
1. 为什么用这张图片？
2. 为什么放在这个位置？
3. 为什么是这个风格？

---

**Made with ❤️ by Orange and HAHA**

*让每个AI Agent都能成为优秀设计师*
