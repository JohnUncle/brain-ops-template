# Contributing to Brain-Ops Template

Thanks for helping improve Brain-Ops! Here's how to contribute.

## Ways to Contribute

- **Bug reports** — open an issue with steps to reproduce
- **Feature suggestions** — open an issue with "Feature:" prefix
- **Translations** — help translate docs into more languages
- **Templates** — share useful vault templates (daily notes, wiki pages, etc.)
- **Scripts** — improve init scripts for different platforms
- **Docs** — fix typos, clarify explanations

## Pull Request Process

1. Fork the repo
2. Create a branch: `git checkout -b feat/my-change`
3. Make your changes
4. Test: run `bash scripts/init-kb.sh test-vault` and verify it works
5. Commit with a descriptive message
6. Push and open a PR

## Style Guidelines

- **Agent files** (AGENTS.md, CLAUDE.md): keep it actionable, not philosophical
- **Templates**: use Obsidian-compatible frontmatter, `{{placeholder}}` syntax
- **Scripts**: prefer `#!/usr/bin/env` shebangs, POSIX shell for .sh
- **Markdown**: one blank line before/after headings, wrap long lines at 100

## What We Don't Accept

- Personal content samples (keep it generic)
- Tool-specific configs that depend on paid services
- Breaking changes to the directory structure without discussion

## Questions?

Open a [discussion](https://github.com/JohnUncle/brain-ops-template/discussions).
