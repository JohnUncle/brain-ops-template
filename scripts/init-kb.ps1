# One-click Brain-Ops vault setup (Windows PowerShell)
# Usage: .\init-kb.ps1 -Name my-kb

param(
    [string]$Name = "my-knowledge-base"
)

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$TemplateDir = Split-Path -Parent $ScriptDir

Write-Host "🧠 Creating Brain-Ops vault: $Name" -ForegroundColor Cyan
Write-Host ""

# Step 1: Create directory structure
Write-Host "📁 Creating directories..."
$dirs = @(
    "daily",
    "10-raw",
    "20-wiki/concepts",
    "20-wiki/entities",
    "20-wiki/topics",
    "20-wiki/cases",
    "20-wiki/archive",
    "30-output/reports",
    "30-output/analysis",
    "30-output/sops",
    "40-directions",
    "50-projects",
    "90-archive",
    "templates",
    "00-个人档案"
)

foreach ($dir in $dirs) {
    $fullPath = Join-Path $Name $dir
    if (-not (Test-Path $fullPath)) {
        New-Item -ItemType Directory -Path $fullPath -Force | Out-Null
    }
}

# Step 2: Copy core files
Write-Host "📋 Copying core files..."
Copy-Item "$TemplateDir\AGENTS.md"      "$Name\" -Force
Copy-Item "$TemplateDir\CLAUDE.md"      "$Name\" -Force
Copy-Item "$TemplateDir\INDEX.md"       "$Name\" -Force
Copy-Item "$TemplateDir\SCHEMA.md"      "$Name\" -Force
Copy-Item "$TemplateDir\.gitignore"     "$Name\" -Force
Copy-Item "$TemplateDir\templates\*.md" "$Name\templates\" -Force

# Step 3: Copy folder README files
@("00-个人档案", "10-raw", "20-wiki", "30-output", "40-directions", "50-projects", "90-archive", "daily") | ForEach-Object {
    $src = "$TemplateDir\$_\README.md"
    if (Test-Path $src) {
        Copy-Item $src "$Name\$_\README.md" -Force -ErrorAction SilentlyContinue
    }
}

# Step 4: Create empty LOG.md
New-Item -ItemType File -Path "$Name\LOG.md" -Force | Out-Null

Write-Host ""
Write-Host "✅ Vault created successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "📁 Structure:"
Write-Host "  daily\           — Daily notes"
Write-Host "  10-raw\          — Raw captures (inbox)"
Write-Host "  20-wiki\         — Compiled knowledge"
Write-Host "    ├── concepts\  — Abstract concepts & mental models"
Write-Host "    ├── entities\  — People, books, companies"
Write-Host "    ├── topics\    — Concrete subjects & analyses"
Write-Host "    ├── cases\     — Real-world case studies"
Write-Host "    └── archive\   — Deprecated wiki pages"
Write-Host "  30-output\       — Deliverables"
Write-Host "  40-directions\   — Strategic directions"
Write-Host "  50-projects\     — Active projects"
Write-Host "  90-archive\      — Archive (never delete)"
Write-Host "  templates\       — Obsidian templates"
Write-Host ""
Write-Host "📋 Next steps:"
Write-Host "  1. Edit CLAUDE.md — replace [bracketed] placeholders"
Write-Host "  2. Edit AGENTS.md — replace [bracketed] placeholders"
Write-Host "  3. Open '$Name' as an Obsidian vault"
Write-Host "  4. cd $Name; your AI agent"
Write-Host ""
Write-Host "🔗 Docs: https://github.com/JohnUncle/brain-ops-template"
