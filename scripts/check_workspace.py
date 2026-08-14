# -*- coding: utf-8 -*-
"""工作区健康检查：确认目录结构、规约、记忆模板是否完整。

用法: python scripts/check_workspace.py
"""
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def main():
    root_dir = Path(__file__).parent.parent
    checks = [
        ("AGENTS.md", root_dir / "AGENTS.md"),
        ("workspace.env", root_dir / "workspace.env"),
        ("init.bat", root_dir / "init.bat"),
        ("memory-bank/", root_dir / "memory-bank"),
        ("projects/", root_dir / "projects"),
        ("knowledge/", root_dir / "knowledge"),
        ("rules/", root_dir / "rules"),
        ("scripts/", root_dir / "scripts"),
    ]
    print(f"检查工作区: {root_dir}")
    ok = True
    for name, p in checks:
        if p.exists():
            print(f"  [OK] {name}")
        else:
            print(f"  [MISS] {name} 缺失")
            ok = False
    mb = root_dir / "memory-bank"
    for f in ["projectbrief.md", "productContext.md", "activeContext.md",
              "systemPatterns.md", "techContext.md", "progress.md"]:
        if not (mb / f).exists():
            print(f"  [MISS] memory-bank/{f} 缺失")
            ok = False
    print("\n" + ("[OK] 工作区健康" if ok else "[MISS] 工作区有缺失项"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
