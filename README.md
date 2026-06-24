# Brain-Ops Template 🧠

> PARA + LLMwiki knowledge base template for Obsidian & AI agents (Claude Code / Hermes / OpenClaw).

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Obsidian](https://img.shields.io/badge/Obsidian-Compatible-7C3AED.svg)]()

[中文文档](README_zh.md)

A **direction-driven, semi-automated decision system** — built for knowledge workers who use AI agents daily. It combines PARA methodology with an LLM-native wiki structure, optimized for dual-agent workflows.

## What's Inside

```
brain-ops-template/
├── README.md                  # You are here
├── AGENTS.md                  # Agent protocol (Hermes / OpenClaw entry rules)
├── CLAUDE.md                  # AI entry rules (Claude Code entry rules)
├── INDEX.md                   # Topic index framework
├── SCHEMA.md                  # Naming conventions & metadata specs
├── .gitignore
├── templates/
│   ├── daily-note.md          # Daily journal template
│   ├── raw-capture.md         # Quick capture / inspiration log
│   ├── wiki-concept.md        # Wiki concept page template
│   ├── wiki-entity.md         # Wiki entity page template
│   └── direction.md           # Direction decision template
├── scripts/
│   ├── init-kb.sh             # One-click setup (Mac/Linux)
│   ├── init-kb.bat            # One-click setup (Windows CMD)
│   ├── init-kb.ps1            # One-click setup (Windows PowerShell)
│   └── fix-wikilinks.py       # Wikilink repair tool
├── 00-profile/                # Personal profile (private, not committed)
├── 10-raw/                    # Raw captures & exploration notes
├── 20-wiki/                   # Compiled knowledge
│   ├── concepts/              # Abstract ideas, mental models
│   ├── entities/              # People, books, companies
│   ├── topics/                # Concrete subjects & analyses
│   ├── cases/                 # Real-world case studies
│   └── archive/               # Deprecated wiki pages
├── 30-output/                 # Final deliverables
│   ├── reports/               # Research reports
│   ├── analysis/              # Analysis & breakdowns
│   └── sops/                  # Standard operating procedures
├── 40-directions/             # Active strategic directions
├── 50-projects/               # Active projects (articles, products, etc.)
├── 90-archive/                # Archived & deprecated
└── daily/                     # Daily notes
```

## Philosophy

| Principle | Meaning |
|-----------|---------|
| **Direction-driven** | Start from strategic bets, not random capture |
| **Compile, don't retrieve** | Raw notes → structured wiki, not keyword search |
| **Agent-native** | Designed for AI agents to read, write, and navigate |
| **Dual-agent safe** | `AGENTS.md` for Hermes/OpenClaw, `CLAUDE.md` for Claude Code |
| **Lifecycle explicit** | `raw → wiki → output → archive`, clear stage gates |

## Quick Start

### 1. Clone & Initialize

```bash
git clone https://github.com/JohnUncle/brain-ops-template.git my-kb
cd my-kb
bash scripts/init-kb.sh my-kb
```

### 2. Personalize

Edit these files with your own info:
- `CLAUDE.md` — replace `[bracketed]` placeholders
- `AGENTS.md` — replace `[bracketed]` placeholders
- `INDEX.md` — add your initial topic index

### 3. Open in Obsidian

Open the `my-kb` folder as an Obsidian vault. Enable community plugins:
- Copilot (optional, for AI chat)
- Smart Connections (optional, for embeddings)

### 4. Start Your First Session

```bash
cd my-kb && claude
```

Then tell your AI:
> "I had this idea today: [your idea]. Capture it to raw, then compile into a wiki concept page."

## Agent Startup Sequence

When any AI agent enters this vault, it reads in order:
1. `AGENTS.md` or `CLAUDE.md` (whichever it uses)
2. `INDEX.md` — topic map
3. `SCHEMA.md` — format conventions

## Templates

| Template | For |
|----------|-----|
| `daily-note.md` | Daily journal with sections for captures, decisions, actions |
| `raw-capture.md` | Quick notes before they're structured |
| `wiki-concept.md` | Abstract concepts & mental models |
| `wiki-entity.md` | People, books, tools, companies |
| `direction.md` | Strategic direction with assumptions, metrics, kill criteria |

## Relationship to Other Systems

| System | Brain-Ops |
|--------|-----------|
| **PARA** | Same folder structure (Projects/Areas/Resources/Archives), but adds direction layer |
| **Zettelkasten** | Atomic notes replaced by compiled wiki pages |
| **Second Brain** | Capture → RAW, Develop → WIKI, Express → OUTPUT |

## FAQ

**Why two agent files (AGENTS.md + CLAUDE.md)?**

Claude Code reads `CLAUDE.md` on startup. Hermes and OpenClaw read `AGENTS.md`. They contain overlapping but slightly different content — `CLAUDE.md` focuses on task routing, `AGENTS.md` on collaboration rules.

**Can I use just one agent?**

Yes. Delete the file you don't need. The template works fine with either.

**What goes in 00-profile/ vs 40-directions/?**

- `00-profile/` = slow-changing personal facts (bio, resume, skill tree)
- `40-directions/` = active strategic bets with kill criteria

**How is this different from Notion/Obsidian templates?**

Brain-Ops is designed for AI agents to manipulate, not just humans to browse. Every file follows a predictable schema that agents can parse and navigate.

## License

MIT — use it, modify it, sell it, just keep the attribution.

---

Built by [JohnUncle](https://github.com/JohnUncle)
