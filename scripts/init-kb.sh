#!/bin/bash
# One-click Brain-Ops vault setup
# Usage: cd to where you want the vault, then run:
#   bash /path/to/init-kb.sh my-kb
# Or from the template repo root:
#   bash scripts/init-kb.sh my-kb

set -e

KB_NAME="${1:-my-knowledge-base}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TEMPLATE_DIR="$(dirname "$SCRIPT_DIR")"

echo "🧠 Creating Brain-Ops vault: $KB_NAME"
echo ""

# Step 1: Create directory structure
echo "📁 Creating directories..."
mkdir -p "$KB_NAME"/{daily,10-raw}
mkdir -p "$KB_NAME"/20-wiki/{concepts,entities,topics,cases,archive}
mkdir -p "$KB_NAME"/30-output/{reports,analysis,sops}
mkdir -p "$KB_NAME"/40-directions
mkdir -p "$KB_NAME"/50-projects
mkdir -p "$KB_NAME"/90-archive
mkdir -p "$KB_NAME"/templates
mkdir -p "$KB_NAME"/00-个人档案

# Step 2: Copy core files from template
echo "📋 Copying core files..."
cp "$TEMPLATE_DIR"/AGENTS.md      "$KB_NAME/"
cp "$TEMPLATE_DIR"/CLAUDE.md      "$KB_NAME/"
cp "$TEMPLATE_DIR"/INDEX.md       "$KB_NAME/"
cp "$TEMPLATE_DIR"/SCHEMA.md      "$KB_NAME/"
cp "$TEMPLATE_DIR"/.gitignore     "$KB_NAME/"
cp "$TEMPLATE_DIR"/templates/*.md "$KB_NAME"/templates/

# Step 3: Copy folder README files
for dir in 00-个人档案 10-raw 20-wiki 30-output 40-directions 50-projects 90-archive daily; do
    if [ -f "$TEMPLATE_DIR/$dir/README.md" ]; then
        cp "$TEMPLATE_DIR/$dir/README.md" "$KB_NAME/$dir/"
    fi
done

# Step 4: Create empty LOG.md
touch "$KB_NAME"/LOG.md

echo ""
echo "✅ Vault created successfully!"
echo ""
echo "📁 Structure:"
echo "  daily/           — Daily notes"
echo "  10-raw/          — Raw captures (inbox)"
echo "  20-wiki/         — Compiled knowledge"
echo "    ├── concepts/  — Abstract concepts & mental models"
echo "    ├── entities/  — People, books, companies"
echo "    ├── topics/    — Concrete subjects & analyses"
echo "    ├── cases/     — Real-world case studies"
echo "    └── archive/   — Deprecated wiki pages"
echo "  30-output/       — Deliverables"
echo "    ├── reports/   — Research reports"
echo "    ├── analysis/  — Analysis & breakdowns"
echo "    └── sops/      — Standard operating procedures"
echo "  40-directions/   — Strategic directions"
echo "  50-projects/     — Active projects"
echo "  90-archive/      — Archive (never delete)"
echo "  templates/       — Obsidian templates"
echo "  00-个人档案/      — Personal profile (private)"
echo ""
echo "📋 Next steps:"
echo "  1. Edit CLAUDE.md — replace [bracketed] placeholders"
echo "  2. Edit AGENTS.md — replace [bracketed] placeholders"
echo "  3. Open '$KB_NAME' as an Obsidian vault"
echo "  4. cd $KB_NAME && your AI agent"
echo ""
echo "🔗 Docs: https://github.com/JohnUncle/brain-ops-template"
