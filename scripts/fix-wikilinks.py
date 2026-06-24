#!/usr/bin/env python3
"""
修复 brain-ops 知识库中因目录重构导致的断裂 wikilinks。
只替换目标文件确实存在的映射；目标文件不存在的标记为待人工审核。
"""

import os
import re
import sys
from pathlib import Path

VAULT = Path("/Users/hondopan/knowlege/brain-ops")

# 排除目录
EXCLUDE_DIRS = {'.git', '.obsidian', '.smart-env', '.claude'}

# 映射规则
EXACT_MAP = {
    # 02-探索笔记/项目- → 10-raw/探索-
    "02-探索笔记/项目-外贸获客工具调研": "10-raw/探索-外贸获客工具调研",
    "02-探索笔记/项目-外贸Chrome插件竞品分析": "10-raw/探索-外贸Chrome插件竞品分析",
    "02-探索笔记/项目-外贸B2B获客工具英文分析": "10-raw/探索-外贸B2B获客工具英文分析",
    "02-探索笔记/项目-外贸获客双平台探路计划": "10-raw/探索-外贸获客双平台探路计划",
    "02-探索笔记/项目-副业方向选择与月入两万计划-2026-05-27": "10-raw/探索-副业方向选择与月入两万计划-2026-05-27",
    "02-探索笔记/项目-内容探路-程序员副业方向-2026-06-04": "10-raw/探索-内容探路-程序员副业方向-2026-06-04",
    "02-探索笔记/项目-Agency-Agents-ZH智能体库": "20-wiki/concepts/Agency-Agents-ZH智能体库",
    "02-探索笔记/项目-视频号塔罗带货/脚本-塔罗-v1": "10-raw/探索-视频号塔罗带货-脚本-v1",
    "02-探索笔记/项目-视频号心理测试带货/脚本-心理测评-v2": "10-raw/探索-视频号心理测试带货-脚本-v2",
    
    # 00-个人看板 → 00-个人档案
    "00-个人看板/屿川说明书": "00-个人档案/屿川说明书",
    "00-个人看板/当前状态": "00-个人档案/当前状态",
    "00-个人看板/成长路线": "00-个人档案/成长路线",
    "00-个人看板/背景档案": "00-个人档案/背景档案",
    
    # 20-wiki/Notes → concepts/entities/topics/archive
    "20-wiki/Notes/AI工作流-自动化的超级机会": "20-wiki/concepts/AI工作流-自动化的超级机会",
    "20-wiki/Notes/OPC一人公司-从工具到商业系统-2026-06-04": "20-wiki/concepts/OPC一人公司-从工具到商业系统-2026-06-04",
    "20-wiki/Notes/方法论与思维模型总纲": "20-wiki/concepts/方法论与思维模型总纲",
    "20-wiki/Notes/期望值决策模型": "20-wiki/concepts/期望值决策模型",
    "20-wiki/Notes/知识-纪钟AI开发工具与角色分工": "20-wiki/concepts/知识-纪钟AI开发工具与角色分工",
    "20-wiki/Notes/纪钟-新人-找方向-思维": "20-wiki/entities/纪钟-新人-找方向-思维",
    "20-wiki/Notes/叁斤-Obsidian+ClaudeCode知识库拆解-原文": "20-wiki/entities/叁斤-Obsidian+ClaudeCode知识库拆解-原文",
    "20-wiki/Notes/叁斤-Obsidian+ClaudeCode知识库拆解": "20-wiki/topics/叁斤-Obsidian+ClaudeCode知识库拆解",
    "20-wiki/Notes/生财新手使用指南": "20-wiki/topics/生财新手使用指南",
    "20-wiki/Notes/能力总清单-2026-06-06": "20-wiki/topics/能力总清单-2026-06-06",
    "20-wiki/Notes/调教记录": "20-wiki/topics/调教记录",
    "20-wiki/Notes/AI编程-海外产品实战": "20-wiki/topics/AI编程-海外产品实战",
    "20-wiki/Notes/小红书运营-笔记连爆与流量续费-2026-06-05": "20-wiki/topics/小红书运营-笔记连爆与流量续费-2026-06-05",
    "20-wiki/Notes/本地知识库重塑思路": "20-wiki/topics/本地知识库重塑思路",
    "20-wiki/Notes/《亦仁百问百答》精读总结": "20-wiki/entities/《亦仁百问百答》精读总结",
    "20-wiki/Notes/《亦仁益语》精读总结": "20-wiki/entities/《亦仁益语》精读总结",
    "20-wiki/Notes/《人生亏钱指南》精读总结": "20-wiki/topics/《人生亏钱指南》精读总结",
    "20-wiki/Notes/《生财AI宝典》笔记索引": "20-wiki/entities/《生财AI宝典》笔记索引",
    "20-wiki/Notes/知识-ao多智能体内容创作工作流": "90-archive/知识-ao多智能体内容创作工作流",
    
    # 30-output/ → 50-projects or archive
    "30-output/公众号-半卷沉香/AGENTS": "50-projects/公众号-半卷沉香/AGENTS",
    "30-output/公众号-半卷沉香/选题与发布记录": "50-projects/公众号-半卷沉香/选题与发布记录",
    "30-output/小红书-阿吾/小红书-调研2个月放弃外贸方向-2026-06-04": "50-projects/小红书-阿吾/小红书-调研2个月放弃外贸方向-2026-06-04",
    "30-output/小红书-阿吾/小红书拆解-开发信工具第一批": "90-archive/小红书拆解-开发信工具第一批",
}

# 无法自动映射的旧链接（目标文件已删除）
UNMAPPABLE = [
    "02-探索笔记/内容素材/公众号-第一篇-程序员为什么做开发信工具",
    "30-output/公众号-半卷沉香/公众号选题调研SOP",
    "30-output/公众号-半卷沉香/公众号-程序员做副业最蠢的就是只做工具-2026-06-04",
    "30-output/公众号-半卷沉香/公众号-程序员用AI自动发小红书被平台警告了-2026-06-05",
    "30-output/公众号-半卷沉香/公众号-第一篇-程序员为什么做开发信工具",
    "30-output/公众号-半卷沉香/发布计划-2026-W23-06-05",
]


def should_skip_dir(dirpath: str) -> bool:
    parts = set(Path(dirpath).relative_to(VAULT).parts)
    return bool(parts & EXCLUDE_DIRS)


def fix_wikilink(match: re.Match) -> str:
    full = match.group(0)
    inner = match.group(1)
    
    if '|' in inner:
        path_part, display = inner.split('|', 1)
    else:
        path_part = inner
        display = None
    
    path_part = path_part.lstrip('./')
    
    if path_part in EXACT_MAP:
        new_path = EXACT_MAP[path_part]
        target = VAULT / f"{new_path}.md"
        if not target.exists():
            target = VAULT / new_path
        if not target.exists():
            print(f"  ⚠️  Mapped target missing: {path_part} → {new_path}")
            return full
        
        if display:
            return f"[[{new_path}|{display}]]"
        else:
            return f"[[{new_path}]]"
    
    if path_part in UNMAPPABLE:
        return full
    
    return full


def main():
    stats = {"fixed": 0, "files": 0}
    
    for root, dirs, filenames in os.walk(VAULT):
        if should_skip_dir(root):
            dirs.clear()
            continue
        
        for filename in filenames:
            if not filename.endswith('.md'):
                continue
            
            filepath = Path(root) / filename
            relpath = filepath.relative_to(VAULT)
            
            try:
                content = filepath.read_text(encoding='utf-8')
            except Exception as e:
                print(f"  ⚠️  Cannot read {relpath}: {e}")
                continue
            
            new_content = re.sub(r'\[\[([^\]]+)\]\]', fix_wikilink, content)
            
            if new_content != content:
                stats["files"] += 1
                filepath.write_text(new_content, encoding='utf-8')
                print(f"✅ {relpath}")
                stats["fixed"] += 1
    
    print(f"\n{'='*50}")
    print(f"修复完成：修改了 {stats['files']} 个文件")
    
    print(f"\n⚠️  以下旧链接无法自动映射（目标文件已删除），需要人工审核：")
    unmappable_found = False
    for old_path in UNMAPPABLE:
        safe_path = old_path.replace('(', '\\(').replace(')', '\\)').replace('《', '\\《').replace('》', '\\》')
        result = os.popen(f'cd "{VAULT}" && grep -rl "\\[\\[{safe_path}" --include="*.md" 2>/dev/null').read().strip()
        if result:
            unmappable_found = True
            files = result.split('\n')
            print(f"  [{old_path}]")
            for f in files:
                print(f"    → 位于: {f}")
    
    if not unmappable_found:
        print("  (所有不可映射的链接已不存在于任何文件中)")
    
    print(f"\n建议：对以上标记的链接，手动删除或替换为正确路径。")


if __name__ == '__main__':
    main()
