# Brain-Ops 知识库模板 🧠

> 面向 Obsidian + AI 助手（Claude Code / Hermes / OpenClaw）的 PARA + LLMwiki 知识库模板。

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Obsidian](https://img.shields.io/badge/Obsidian-Compatible-7C3AED.svg)]()

一套「方向驱动 + 半自动决策」的知识库系统，专为日常使用 AI 助手的知识工作者设计。融合 PARA 方法论与 LLM 原生 wiki 结构，针对双 Agent 工作流优化。

[English README](README.md)

## 包含什么

```
brain-ops-template/
├── README.md                  # 英文文档
├── README_zh.md               # 你在这里
├── AGENTS.md                  # Hermes / OpenClaw 入口规则
├── CLAUDE.md                  # Claude Code 入口规则
├── INDEX.md                   # 主题索引框架
├── SCHEMA.md                  # 命名规范与元数据标准
├── .gitignore
├── templates/
│   ├── daily-note.md          # 每日笔记模板
│   ├── raw-capture.md         # 灵感捕获模板
│   ├── wiki-concept.md        # Wiki 概念页模板
│   ├── wiki-entity.md         # Wiki 实体页模板
│   └── direction.md           # 方向决策模板
├── scripts/
│   ├── init-kb.sh             # 一键初始化（Mac/Linux）
│   ├── init-kb.bat            # 一键初始化（Windows CMD）
│   ├── init-kb.ps1            # 一键初始化（Windows PowerShell）
│   └── fix-wikilinks.py       # Wikilink 修复工具
├── 00-profile/                # 个人档案（私有，不提交）
├── 10-raw/                    # 原始捕获与探索笔记
├── 20-wiki/                   # 编译后的知识
│   ├── concepts/              # 抽象概念与思维模型
│   ├── entities/              # 人物、书籍、公司
│   ├── topics/                # 具体主题与分析
│   ├── cases/                 # 真实案例
│   └── archive/               # 已废弃 wiki 页面
├── 30-output/                 # 最终交付物
│   ├── reports/               # 研究报告
│   ├── analysis/              # 分析与拆解
│   └── sops/                  # 标准操作流程
├── 40-directions/             # 战略方向
├── 50-projects/               # 进行中的项目
├── 90-archive/                # 归档
└── daily/                     # 每日笔记
```

## 核心理念

| 理念 | 含义 |
|------|------|
| **方向驱动** | 从战略判断出发，而非随机捕获 |
| **编译而非检索** | 原始笔记 → 结构化 wiki，不是关键词搜索 |
| **Agent 原生** | 为 AI 读写、导航而设计 |
| **双 Agent 安全** | `AGENTS.md` 给 Hermes/OpenClaw，`CLAUDE.md` 给 Claude Code |
| **生命周期明确** | `raw → wiki → output → archive`，阶段门清晰 |

## 快速开始

### 1. 克隆并初始化

```bash
git clone https://github.com/JohnUncle/brain-ops-template.git my-kb
cd my-kb
bash scripts/init-kb.sh my-kb
```

### 2. 个性化

编辑以下文件，替换你自己的信息：
- `CLAUDE.md` — 替换 `[方括号]` 占位内容
- `AGENTS.md` — 替换 `[方括号]` 占位内容
- `INDEX.md` — 添加你的初始主题索引

### 3. 用 Obsidian 打开

将 `my-kb` 文件夹作为 Obsidian 仓库打开。推荐开启社区插件：
- Copilot（可选，AI 对话）
- Smart Connections（可选，嵌入搜索）

### 4. 开始第一个会话

```bash
cd my-kb && claude
```

然后告诉 AI：
> "我今天有个想法：[写你的想法]。帮我捕获到 raw，然后编译成一篇 wiki 概念文章。"

## Agent 启动流程

任何 AI Agent 进入本知识库时，按顺序读取：
1. `AGENTS.md` 或 `CLAUDE.md`（取决于使用哪个 Agent）
2. `INDEX.md` — 主题地图
3. `SCHEMA.md` — 格式规范

## 模板

| 模板 | 用途 |
|------|------|
| `daily-note.md` | 每日日记，含捕获、决策、行动 |
| `raw-capture.md` | 结构前的快速笔记 |
| `wiki-concept.md` | 抽象概念与思维模型 |
| `wiki-entity.md` | 人物、书籍、工具、公司 |
| `direction.md` | 战略方向，含假设、指标、止损标准 |

## 与其他系统的关系

| 系统 | Brain-Ops 的关系 |
|------|------------------|
| **PARA** | 相同的文件夹结构，但增加了方向层 |
| **Zettelkasten** | 原子笔记被编译后的 wiki 页面替代 |
| **第二大脑** | 捕获→RAW，开发→WIKI，表达→OUTPUT |

## FAQ

**为什么有两个 Agent 文件（AGENTS.md + CLAUDE.md）？**

Claude Code 启动时读 `CLAUDE.md`，Hermes 和 OpenClaw 读 `AGENTS.md`。内容有重叠但侧重不同——`CLAUDE.md` 侧重任务路由，`AGENTS.md` 侧重协作规则。

**可以只用一种 Agent 吗？**

可以。删掉不需要的文件即可。

**00-profile 和 40-directions 有什么区别？**

- `00-profile/` = 变化慢的个人事实（简历、技能树）
- `40-directions/` = 有止损条件的活跃战略 bets

**和 Notion/Obsidian 模板有什么不同？**

Brain-Ops 是为 AI Agent 读写而设计的，不只是给人浏览。每个文件遵循可预测的 schema，Agent 可以解析和导航。

## License

MIT — 自由使用、修改、商用，保留署名即可。

---

作者：[JohnUncle](https://github.com/JohnUncle)
