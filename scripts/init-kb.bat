@echo off
chcp 65001 >nul 2>&1
REM One-click Brain-Ops vault setup (Windows CMD)
REM Usage: init-kb.bat [name]

set KB_NAME=%1
if "%KB_NAME%"=="" set KB_NAME=my-knowledge-base
set SCRIPT_DIR=%~dp0
set TEMPLATE_DIR=%SCRIPT_DIR%..

echo 🧠 Creating Brain-Ops vault: %KB_NAME%
echo.

REM Step 1: Create directory structure
echo 📁 Creating directories...
mkdir "%KB_NAME%\daily" 2>nul
mkdir "%KB_NAME%\10-raw" 2>nul
mkdir "%KB_NAME%\20-wiki\concepts" 2>nul
mkdir "%KB_NAME%\20-wiki\entities" 2>nul
mkdir "%KB_NAME%\20-wiki\topics" 2>nul
mkdir "%KB_NAME%\20-wiki\cases" 2>nul
mkdir "%KB_NAME%\20-wiki\archive" 2>nul
mkdir "%KB_NAME%\30-output\reports" 2>nul
mkdir "%KB_NAME%\30-output\analysis" 2>nul
mkdir "%KB_NAME%\30-output\sops" 2>nul
mkdir "%KB_NAME%\40-directions" 2>nul
mkdir "%KB_NAME%\50-projects" 2>nul
mkdir "%KB_NAME%\90-archive" 2>nul
mkdir "%KB_NAME%\templates" 2>nul
mkdir "%KB_NAME%\00-个人档案" 2>nul

REM Step 2: Copy core files
echo 📋 Copying core files...
copy /Y "%TEMPLATE_DIR%\AGENTS.md"      "%KB_NAME%\" >nul
copy /Y "%TEMPLATE_DIR%\CLAUDE.md"      "%KB_NAME%\" >nul
copy /Y "%TEMPLATE_DIR%\INDEX.md"       "%KB_NAME%\" >nul
copy /Y "%TEMPLATE_DIR%\SCHEMA.md"      "%KB_NAME%\" >nul
copy /Y "%TEMPLATE_DIR%\.gitignore"     "%KB_NAME%\" >nul
copy /Y "%TEMPLATE_DIR%\templates\*.md" "%KB_NAME%\templates\" >nul

REM Step 3: Copy folder README files
copy /Y "%TEMPLATE_DIR%\00-个人档案\README.md"  "%KB_NAME%\00-个人档案\" >nul 2>&1
copy /Y "%TEMPLATE_DIR%\10-raw\README.md"       "%KB_NAME%\10-raw\" >nul 2>&1
copy /Y "%TEMPLATE_DIR%\20-wiki\README.md"      "%KB_NAME%\20-wiki\" >nul 2>&1
copy /Y "%TEMPLATE_DIR%\30-output\README.md"    "%KB_NAME%\30-output\" >nul 2>&1
copy /Y "%TEMPLATE_DIR%\40-directions\README.md" "%KB_NAME%\40-directions\" >nul 2>&1
copy /Y "%TEMPLATE_DIR%\50-projects\README.md"  "%KB_NAME%\50-projects\" >nul 2>&1
copy /Y "%TEMPLATE_DIR%\90-archive\README.md"   "%KB_NAME%\90-archive\" >nul 2>&1
copy /Y "%TEMPLATE_DIR%\daily\README.md"        "%KB_NAME%\daily\" >nul 2>&1

REM Step 4: Create empty LOG.md
type nul > "%KB_NAME%\LOG.md"

echo.
echo ✅ Vault created successfully!
echo.
echo 📁 Structure:
echo   daily\           — Daily notes
echo   10-raw\          — Raw captures (inbox)
echo   20-wiki\         — Compiled knowledge
echo     ├── concepts\  — Abstract concepts
echo     ├── entities\  — People, books, companies
echo     ├── topics\    — Concrete subjects
echo     ├── cases\     — Case studies
echo     └── archive\   — Deprecated wiki
echo   30-output\       — Deliverables
echo   40-directions\   — Strategic directions
echo   50-projects\     — Active projects
echo   90-archive\      — Archive (never delete)
echo   templates\       — Obsidian templates
echo.
echo 📋 Next steps:
echo   1. Edit CLAUDE.md — replace [bracketed] placeholders
echo   2. Edit AGENTS.md — replace [bracketed] placeholders
echo   3. Open '%KB_NAME%' as an Obsidian vault
echo   4. cd %KB_NAME% ^&^& your AI agent
echo.
pause
