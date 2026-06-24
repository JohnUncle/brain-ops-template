# 一键创建知识库目录结构（Windows PowerShell 版）
# 用法：右键 → 使用 PowerShell 运行，或执行 .\init-kb.ps1 [-Name my-kb]

param(
    [string]$Name = "my-knowledge-base"
)

Write-Host "🧠 正在创建知识库：$Name" -ForegroundColor Cyan

$dirs = @(
    "daily",
    "10-raw",
    "20-wiki/concepts",
    "20-wiki/entities",
    "20-wiki/topics",
    "20-wiki/SOPs",
    "30-output/articles",
    "30-output/posts",
    "30-output/reports",
    "40-directions",
    "50-projects",
    "90-archive",
    "templates"
)

foreach ($dir in $dirs) {
    $fullPath = Join-Path $Name $dir
    if (-not (Test-Path $fullPath)) {
        New-Item -ItemType Directory -Path $fullPath -Force | Out-Null
    }
}

Write-Host "✅ 目录结构创建完成" -ForegroundColor Green
Write-Host ""
Write-Host "📁 目录结构："
Write-Host "  daily\          — 每日笔记"
Write-Host "  10-raw\         — 捕获箱（只增不改）"
Write-Host "  20-wiki\        — 结构化知识"
Write-Host "    ├── concepts\ — 概念（方法论）"
Write-Host "    ├── entities\ — 实体（人/组织）"
Write-Host "    └── topics\   — 主题（综合分析）"
Write-Host "  30-output\      — 内容产出"
Write-Host "  40-directions\  — 方向决策"
Write-Host "  50-projects\    — 实战项目"
Write-Host "  90-archive\     — 归档（永不删除）"
Write-Host "  templates\      — Obsidian 模板"
Write-Host ""
Write-Host "📋 下一步："
Write-Host "  1. 将 CLAUDE.md、SCHEMA.md、INDEX.md 复制到 $Name\"
Write-Host "  2. 将 templates\ 中的模板复制到 $Name\templates\"
Write-Host "  3. 用 Obsidian 打开 $Name 作为 vault"
Write-Host "  4. 在终端中运行：cd $Name; claude"
