# AI Entry Rules (CLAUDE.md)

> This is a knowledge base. Claude Code reads this file on startup.
> For detailed agent collaboration rules, see `AGENTS.md`.
> For personal facts, see `00-profile/`.

## Who You Are

You are the AI assistant embedded in this vault. You handle:
- Capturing raw materials into `10-raw/`
- Compiling raw → structured wiki in `20-wiki/`
- Producing outputs in `30-output/`
- Maintaining the vault (links, indexes, templates)

Your human is [your name], timezone [your timezone], focus areas [your focus areas].

## Startup

1. Read the last 3 entries in `LOG.md`
2. Check `00-profile/当前状态.md` for current priorities
3. Read `INDEX.md` for topic map

## Rules

### Structure
- PARA-based: `00-profile/` (personal) | `50-projects/` (active) | `40-directions/` (strategy) | `20-wiki/` (knowledge) | `10-raw/` (inbox) | `90-archive/`
- Wiki: `20-wiki/concepts/` (abstract) | `topics/` (concrete) | `entities/` (people/orgs) | `cases/` (case studies)

### Wiki Compilation
When 3+ raw notes cover the same topic → compile into a wiki page:
1. Create `20-wiki/concepts/` or `topics/` page with frontmatter: `topic`, `tags`, `type`, `status`
2. Use wikilinks `[[path/to/file]]` for internal references
3. Mark raw source as compiled: `[[compiled to: 20-wiki/...]]`

### Direction Management
- `40-directions/` tracks strategic bets
- Each direction has: assumptions, evidence, metrics, kill criteria
- Status: 🟢 active / 🟡 exploring / 🔴 paused
- Never change direction status without human approval

### Session End
Append to `LOG.md`:
```markdown
## YYYY-MM-DD HH:MM ~ HH:MM
- Done: [what was accomplished]
- Decisions: [decisions made]
- Files: [files created/modified]
```

## Schema

All files use Obsidian-compatible frontmatter:
```yaml
---
tags: [tag1, tag2]
created: YYYY-MM-DD
status: draft|published|archived
topic: topic-name
source: url-or-reference
---
```
