@echo off
chcp 65001 >nul 2>&1
REM 一键创建知识库目录结构（Windows 版）
REM 用法：双击运行，或在命令行执行 init-kb.bat [名称]

set KB_NAME=%1
if "%KB_NAME%"=="" set KB_NAME=my-knowledge-base

echo 🧠 正在创建知识库：%KB_NAME%

mkdir "%KB_NAME%\daily" 2>nul
mkdir "%KB_NAME%\10-raw" 2>nul
mkdir "%KB_NAME%\20-wiki\concepts" 2>nul
mkdir "%KB_NAME%\20-wiki\entities" 2>nul
mkdir "%KB_NAME%\20-wiki\topics" 2>nul
mkdir "%KB_NAME%\20-wiki\SOPs" 2>nul
mkdir "%KB_NAME%\30-output\articles" 2>nul
mkdir "%KB_NAME%\30-output\posts" 2>nul
mkdir "%KB_NAME%\30-output\reports" 2>nul
mkdir "%KB_NAME%\40-directions" 2>nul
mkdir "%KB_NAME%\50-projects" 2>nul
mkdir "%KB_NAME%\90-archive" 2>nul
mkdir "%KB_NAME%\templates" 2>nul

echo ✅ 目录结构创建完成
echo.
echo 📁 目录结构：
echo   daily\          — 每日笔记
echo   10-raw\         — 捕获箱（只增不改）
echo   20-wiki\        — 结构化知识
echo     ├── concepts\ — 概念（方法论）
echo     ├── entities\ — 实体（人/组织）
echo     └── topics\   — 主题（综合分析）
echo   30-output\      — 内容产出
echo   40-directions\  — 方向决策
echo   50-projects\    — 实战项目
echo   90-archive\     — 归档（永不删除）
echo   templates\      — Obsidian 模板
echo.
echo 📋 下一步：
echo   1. 将 CLAUDE.md、SCHEMA.md、INDEX.md 复制到 %KB_NAME%\
echo   2. 将 templates\ 中的模板复制到 %KB_NAME%\templates\
echo   3. 用 Obsidian 打开 %KB_NAME% 作为 vault
echo   4. 在终端中运行：cd %KB_NAME% ^&^& claude
echo.
pause
