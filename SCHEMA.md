---
tags: [meta, schema]
created: YYYY-MM-DD
type: standard
---

# Vault Schema

Naming conventions, metadata specs, and structural rules for this knowledge base.

## Directory Map

| Folder | Purpose | Content Type |
|--------|---------|-------------|
| `00-profile/` | Personal profile | Bio, resume, skill tree, cognitive models |
| `10-raw/` | Inbox / raw captures | Unstructured notes, web clips, exploration |
| `20-wiki/concepts/` | Abstract knowledge | Mental models, frameworks, principles |
| `20-wiki/topics/` | Concrete knowledge | Specific subjects, analyses, guides |
| `20-wiki/entities/` | Named entities | People, books, companies, tools |
| `20-wiki/cases/` | Case studies | Real-world examples with context |
| `20-wiki/archive/` | Deprecated wiki | Retired or superseded pages |
| `30-output/reports/` | Research reports | Compiled analysis with citations |
| `30-output/analysis/` | Analysis | Breakdowns, comparisons, evaluations |
| `30-output/sops/` | SOPs | Standard operating procedures |
| `40-directions/` | Strategic direction | Active bets with assumptions & metrics |
| `50-projects/` | Active projects | Articles, products, campaigns |
| `90-archive/` | Archive | Deprecated content (never delete) |
| `daily/` | Daily notes | Journal entries `YYYY-MM-DD.md` |

## Frontmatter Fields

```yaml
---
tags: [tag1, tag2]          # Required: kebab-case or Chinese
created: YYYY-MM-DD          # Required: creation date
updated: YYYY-MM-DD          # Optional: last modified
status: draft|published|archived  # Content lifecycle
type: concept|topic|entity|case|report|sop|direction  # Content type
topic: topic-name            # Optional: canonical topic for INDEX.md
source: url-or-reference     # Optional: original source
summary: one-line-summary    # Optional: used by INDEX.md
---
```

## Tag Conventions

- Use kebab-case for English: `#ai-coding`, `#desktop-agent`
- Use Chinese for domain terms: `#虚拟产品`, `#副业方向`
- Max 5 tags per file
- See `glossary.md` for canonical tag definitions

## Wikilink Format

```markdown
[[20-wiki/concepts/Mental-Model-Name]]   # Absolute from root
[[../10-raw/raw-note]]                    # Relative (same folder depth)
```

## File Naming

| Type | Pattern | Example |
|------|---------|---------|
| Raw capture | `descriptive-name.md` | `探索-AI工具调研.md` |
| Wiki concept | `Concept-Name.md` | `期望值决策模型.md` |
| Wiki topic | `Topic-Description.md` | `公众号起号SOP.md` |
| Wiki entity | `Entity-Name.md` | `纳瓦尔.md` |
| Daily note | `YYYY-MM-DD.md` | `2026-06-24.md` |
| Output | `YYYY-MM-DD-description.md` | `2026-06-24-weekly-review.md` |
| Direction | `direction-name.md` | `ai办公工具.md` |

## Status Indicators

| Indicator | Meaning |
|-----------|---------|
| 🟢 | Active / published |
| 🟡 | Exploring / draft |
| 🔴 | Paused / deprecated |
| ⚪ | Not started |
