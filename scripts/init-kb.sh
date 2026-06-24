#!/bin/bash
# 一键创建知识库目录结构
# 用法：cd 到你想放知识库的位置，运行 bash init-kb.sh [名称]

KB_NAME="${1:-my-knowledge-base}"

echo "🧠 正在创建知识库：$KB_NAME"

mkdir -p "$KB_NAME"/{daily,10-raw,20-wiki/{concepts,entities,topics,SOPs},30-output/{articles,posts,reports},40-directions,50-projects,90-archive,templates}

echo "✅ 目录结构创建完成"
echo ""
echo "📁 目录结构："
echo "  daily/          — 每日笔记"
echo "  10-raw/         — 捕获箱（只增不改）"
echo "  20-wiki/        — 结构化知识"
echo "    ├── concepts/ — 概念（方法论）"
echo "    ├── entities/ — 实体（人/组织）"
echo "    └── topics/   — 主题（综合分析）"
echo "  30-output/      — 内容产出"
echo "  40-directions/  — 方向决策"
echo "  50-projects/    — 实战项目"
echo "  90-archive/     — 归档（永不删除）"
echo "  templates/      — Obsidian 模板"
echo ""
echo "📋 下一步："
echo "  1. 将 CLAUDE.md、SCHEMA.md、INDEX.md 复制到 $KB_NAME/"
echo "  2. 将 templates/ 中的模板复制到 $KB_NAME/templates/"
echo "  3. 用 Obsidian 打开 $KB_NAME 作为 vault"
echo "  4. cd $KB_NAME && claude"
