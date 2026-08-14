# -*- coding: utf-8 -*-
"""反膨胀体检：扫描工作区超长文件/超大文档。

红线（rules/anti-bloat.md）：
- 源码单文件 800 行硬上限，400 行软上限
- Markdown 超过 50 KB
- 非源码文件超过 1 MB

用法: python scripts/check_anti_bloat.py
"""
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CODE_EXTS = {".py", ".js", ".ts", ".tsx", ".jsx", ".java", ".go", ".rs",
             ".c", ".cpp", ".sh", ".ps1", ".bat", ".sql", ".html", ".css", ".vue"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", "_archive", "_backups",
             "dist", "build", ".venv", ".gitkeep"}


def root():
    env = Path(__file__).parent.parent / "workspace.env"
    if env.exists():
        # utf-8-sig 自动去除 BOM，兼容 init.bat(ANSI)/init.ps1(UTF8 BOM) 两种生成方式
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            if line.startswith("WORKSPACE_ROOT="):
                return Path(line.split("=", 1)[1])
    return Path(__file__).parent.parent


def main():
    root_dir = root()
    print(f"体检工作区: {root_dir}")
    issues = []
    for f in root_dir.rglob("*"):
        if not f.is_file() or f.name in SKIP_DIRS:
            continue
        if any(part in SKIP_DIRS for part in f.parts):
            continue
        rel = f.relative_to(root_dir)
        size = f.stat().st_size
        suffix = f.suffix.lower()
        if suffix in CODE_EXTS:
            try:
                lines = sum(1 for _ in open(f, encoding="utf-8", errors="ignore"))
            except Exception:
                continue
            if lines > 800:
                issues.append(f"RED   源码超硬上限(>800行): {rel} ({lines} 行)")
            elif lines > 400:
                issues.append(f"YELLOW 源码超软上限(>400行): {rel} ({lines} 行)")
        elif suffix in (".md", ".markdown") and size > 50 * 1024:
            issues.append(f"ORANGE Markdown 超 50KB: {rel} ({size // 1024} KB)")
        elif suffix not in CODE_EXTS and size > 1024 * 1024:
            issues.append(f"RED   大文件超 1MB: {rel} ({size // 1024 // 1024} MB)")
    if issues:
        print(f"\n发现 {len(issues)} 个膨胀问题：")
        for i in issues:
            print("  " + i)
        return 1
    print("\nOK 无膨胀问题")
    return 0


if __name__ == "__main__":
    sys.exit(main())
