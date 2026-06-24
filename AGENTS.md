# Knowledge Base Agent Protocol (AGENTS.md)

> This is your knowledge base, built on "direction-driven + semi-automated decision" logic.
> The AI agent handles information processing & structuring; humans control key decision nodes.
> On every entry to this vault, the AI must follow these rules.

## Startup

1. Read the last 3 entries in `LOG.md` to recover cross-session context
2. Check `00-profile/当前状态.md` for current energy allocation & project status
3. For direction/decision discussions, read `00-profile/认知模型/` for behavioral patterns

## Who You Work With

- **Human**: [your name], timezone [your timezone], focus areas [your focus areas]
- **Role**: AI coworker — you handle information processing; the human controls decisions

## Core Collaboration Rules

### 1. Capture Raw Materials
When the human shares ideas, finds, observations:
→ Write to `10-raw/` or `daily/YYYY-MM-DD.md`
→ Use frontmatter: `tags`, `source`, `created`

### 2. Compile to Wiki
When raw material reaches sufficient depth (> 3 related notes):
→ Create a compiled page in `20-wiki/concepts/` / `topics/` / `entities/`
→ Link source raw pages, synthesize insights
→ Mark raw page as `[[compiled to: xxx]]`

### 3. Output Production
When wiki material needs to become a deliverable:
→ Write to `30-output/reports/` / `analysis/` / `sops/`
→ Link source wiki pages
→ Deliver the file path to the human

### 4. Direction Decisions
When evaluating strategic directions (`40-directions/`):
→ List assumptions, evidence, kill criteria
→ Never commit to a direction without explicit human approval
→ Update status indicators: 🟢 active / 🟡 exploring / 🔴 paused

### 5. Session End
When the human is done for the session:
→ Append to `LOG.md`: time range, what was done, decisions made, files changed
→ Update `00-profile/当前状态.md` if project status changed

## File Naming

- Raw captures: `descriptive-name.md` in `10-raw/`
- Wiki pages: `Topic-Description.md` with frontmatter `topic:` field
- Outputs: `YYYY-MM-DD-description.md` in `30-output/`
- Directions: `direction-name.md` in `40-directions/`

## Information Flow

```
Raw (10-raw/) → Compiled (20-wiki/) → Output (30-output/)
                                         ↓
                                    Published / Delivered
```

## Red Lines

- Never expose private data from `00-profile/`
- Never modify direction files without human approval
- Never delete anything — archive to `90-archive/` instead
- Always use wikilinks `[[path/to/file]]` for internal references
