#!/usr/bin/env python3
"""
Migrate existing vault to Brain-Ops template structure.
Use this after `init-kb.sh` to move old files into the new layout.

Usage:
    python migrate-vault.py /path/to/old-vault /path/to/new-vault          # dry-run
    python migrate-vault.py /path/to/old-vault /path/to/new-vault --apply   # apply

What it does:
    1. Copies daily notes matching YYYY-MM-DD.md to new-vault/daily/
    2. Copies non-daily .md files to new-vault/10-raw/ (inbox)
    3. Generates a mapping file for fix-wikilinks.py
"""

import argparse
import os
import re
import shutil
from pathlib import Path

EXCLUDE_DIRS = {'.git', '.obsidian', '.smart-env', '.claude', '.agents', '.gstack'}
EXCLUDE_FILES = {'AGENTS.md', 'CLAUDE.md', 'INDEX.md', 'SCHEMA.md', 'LOG.md', 'README.md', 'README_zh.md'}

DAILY_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}\.md$')


def parse_args():
    p = argparse.ArgumentParser(description='Migrate old vault to Brain-Ops structure')
    p.add_argument('old_vault', help='Path to the old vault')
    p.add_argument('new_vault', help='Path to the new Brain-Ops vault')
    p.add_argument('--apply', action='store_true', help='Apply migration (default: dry-run)')
    return p.parse_args()


def should_skip(path: Path, vault: Path) -> bool:
    try:
        parts = set(path.relative_to(vault).parts)
    except ValueError:
        return False
    if parts & EXCLUDE_DIRS:
        return True
    return path.name in EXCLUDE_FILES


def main():
    args = parse_args()
    old = Path(args.old_vault).resolve()
    new = Path(args.new_vault).resolve()

    if not old.exists():
        print(f"Error: old vault '{old}' does not exist.")
        return 1
    if not new.exists():
        print(f"Error: new vault '{new}' does not exist. Run init-kb.sh first.")
        return 1

    mapping_lines = []
    stats = {"daily": 0, "inbox": 0}

    for root, dirs, filenames in os.walk(old):
        root_path = Path(root)
        
        # Skip excluded dirs
        rel_parts = set(root_path.relative_to(old).parts) if root_path != old else set()
        if rel_parts & EXCLUDE_DIRS:
            dirs.clear()
            continue

        for fname in filenames:
            src = root_path / fname
            if should_skip(src, old):
                continue

            if not fname.endswith('.md'):
                continue

            rel = src.relative_to(old)

            if DAILY_PATTERN.match(fname):
                # Daily note → daily/
                dst = new / 'daily' / fname
                stats["daily"] += 1
            else:
                # Everything else → 10-raw/ (inbox)
                dst = new / '10-raw' / fname
                stats["inbox"] += 1
            
            mapping_lines.append(f"{rel} -> {dst.relative_to(new)}")

            if args.apply:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                print(f"  ✅ {rel} → {dst.relative_to(new)}")
            else:
                print(f"  📋 {rel} → {dst.relative_to(new)}")

    # Write mapping file
    map_path = new / 'scripts' / 'migration-map.txt'
    if mapping_lines:
        if args.apply:
            map_path.parent.mkdir(parents=True, exist_ok=True)
            map_path.write_text('\n'.join(mapping_lines) + '\n', encoding='utf-8')
            print(f"\n📝 Mapping saved to: {map_path.relative_to(new)}")
            print(f"   Run: python scripts/fix-wikilinks.py . --map scripts/migration-map.txt --apply")
        else:
            print(f"\n📝 Would create: scripts/migration-map.txt ({len(mapping_lines)} entries)")

    print(f"\n{'='*50}")
    if args.apply:
        print(f"Done: {stats['daily']} daily notes, {stats['inbox']} inbox files migrated.")
    else:
        print(f"Dry-run: {stats['daily']} daily notes, {stats['inbox']} inbox files would migrate.")
        print("Run with --apply to execute.")
    
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
