#!/usr/bin/env python3
"""
Fix broken wikilinks in a Brain-Ops vault after directory restructuring.

Usage:
    python fix-wikilinks.py /path/to/vault                    # dry-run (list changes)
    python fix-wikilinks.py /path/to/vault --apply             # apply fixes
    python fix-wikilinks.py /path/to/vault --map mappings.txt  # use custom mapping file

Mapping file format (one per line, # for comments):
    old-path.md -> new-path.md
"""

import os
import re
import sys
import argparse
from pathlib import Path

EXCLUDE_DIRS = {'.git', '.obsidian', '.smart-env', '.claude', '.agents'}


def parse_args():
    p = argparse.ArgumentParser(description='Fix broken wikilinks after vault restructuring')
    p.add_argument('vault', help='Path to the Brain-Ops vault')
    p.add_argument('--apply', action='store_true', help='Apply changes (default: dry-run)')
    p.add_argument('--map', help='Mapping file path (old-path -> new-path, one per line)')
    return p.parse_args()


def load_mapping(map_path: str) -> dict:
    mapping = {}
    with open(map_path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if '->' in line:
                old, new = line.split('->', 1)
                mapping[old.strip()] = new.strip()
    return mapping


def should_skip_dir(dirpath: Path, vault: Path) -> bool:
    try:
        parts = set(dirpath.relative_to(vault).parts)
    except ValueError:
        return False
    return bool(parts & EXCLUDE_DIRS)


def fix_wikilink(match: re.Match, mapping: dict, vault: Path, unmappable: set) -> str:
    full = match.group(0)
    inner = match.group(1)
    
    if '|' in inner:
        path_part, display = inner.split('|', 1)
    else:
        path_part = inner
        display = None
    
    path_part = path_part.lstrip('./')
    
    if path_part in mapping:
        new_path = mapping[path_part]
        # Verify target exists
        target = vault / f"{new_path}.md"
        if not target.exists():
            target = vault / new_path
        if not target.exists():
            unmappable.add(path_part)
            return full
        
        if display:
            return f"[[{new_path}|{display}]]"
        else:
            return f"[[{new_path}]]"
    
    return full


def main():
    args = parse_args()
    vault = Path(args.vault).resolve()
    
    if not vault.exists():
        print(f"Error: vault path '{vault}' does not exist.")
        sys.exit(1)
    
    # Load mapping: either from --map file or interactive
    if args.map:
        mapping = load_mapping(args.map)
    else:
        print("No mapping file provided. Create a file with lines like:")
        print("  old-folder/old-name.md -> new-folder/new-name.md")
        print("\nThen run: python fix-wikilinks.py VAULT --map my-mappings.txt --apply")
        sys.exit(1)
    
    if not mapping:
        print("Error: mapping file is empty or has no valid entries.")
        sys.exit(1)
    
    print(f"Loaded {len(mapping)} mapping(s)")
    
    stats = {"fixed": 0, "files": 0}
    unmappable = set()
    
    for root, dirs, filenames in os.walk(vault):
        root_path = Path(root)
        if should_skip_dir(root_path, vault):
            dirs.clear()
            continue
        
        for filename in filenames:
            if not filename.endswith('.md'):
                continue
            
            filepath = root_path / filename
            relpath = filepath.relative_to(vault)
            
            try:
                content = filepath.read_text(encoding='utf-8')
            except Exception as e:
                print(f"  ⚠️  Cannot read {relpath}: {e}")
                continue
            
            new_content = re.sub(
                r'\[\[([^\]]+)\]\]',
                lambda m: fix_wikilink(m, mapping, vault, unmappable),
                content
            )
            
            if new_content != content:
                stats["files"] += 1
                changes = len(re.findall(r'\[\[([^\]]+)\]\]', content)) - len(re.findall(r'\[\[([^\]]+)\]\]', new_content))
                stats["fixed"] += abs(changes)
                if args.apply:
                    filepath.write_text(new_content, encoding='utf-8')
                    print(f"  ✅ Fixed: {relpath}")
                else:
                    print(f"  🔍 Would fix: {relpath}")
    
    print(f"\n{'='*50}")
    if args.apply:
        print(f"Done: modified {stats['files']} file(s), {stats['fixed']} link(s) fixed.")
    else:
        print(f"Dry-run: {stats['files']} file(s) would be modified, {stats['fixed']} link(s).")
        print("Run with --apply to write changes.")
    
    if unmappable:
        print(f"\n⚠️  {len(unmappable)} target(s) not found:")
        for p in sorted(unmappable):
            print(f"  - {p}")


if __name__ == '__main__':
    main()
