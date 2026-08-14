# -*- coding: utf-8 -*-
"""工作区健康检查：确认目录结构、规约、记忆模板、关键脚本是否完整。

用法: python scripts/check_workspace.py
"""
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FILES = ["AGENTS.md", "README.md", "VERSION", "init.bat", "init.ps1",
         "workspace.env", "rules/anti-bloat.md", "rules/usage.md",
         "scripts/check_anti_bloat.py", "scripts/check_workspace.py"]
DIRS = ["memory-bank", "projects", "knowledge", "rules", "scripts",
        "shared", "workflows", "_logs", "_backups", "_archive", "_tmp"]
MEMORY = ["projectbrief.md", "productContext.md", "activeContext.md",
          "systemPatterns.md", "techContext.md", "progress.md"]


def main():
    root_dir = Path(__file__).parent.parent
    print(f"检查工作区: {root_dir}")
    ok = True

    for rel in FILES:
        p = root_dir / rel
        if p.is_file():
            print(f"  [OK] {rel}")
        else:
            print(f"  [MISS] {rel} 缺失")
            ok = False

    for rel in DIRS:
        p = root_dir / rel
        if p.is_dir():
            print(f"  [OK] {rel}/")
        else:
            print(f"  [MISS] {rel}/ 目录缺失")
            ok = False

    mb = root_dir / "memory-bank"
    for f in MEMORY:
        p = mb / f
        if p.is_file() and p.stat().st_size > 0:
            print(f"  [OK] memory-bank/{f}")
        elif p.is_file():
            print(f"  [WARN] memory-bank/{f} 为空")
            ok = False
        else:
            print(f"  [MISS] memory-bank/{f} 缺失")
            ok = False

    # 校验 workspace.env 的 WORKSPACE_ROOT 与本仓库一致
    env = root_dir / "workspace.env"
    if env.is_file():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            if line.startswith("WORKSPACE_ROOT="):
                v = line.split("=", 1)[1].strip()
                if v and Path(v).resolve() != root_dir.resolve():
                    print(f"  [WARN] workspace.env 根路径与仓库不一致: {v}")
                    ok = False
                break

    print("\n" + ("[OK] 工作区健康" if ok else "[MISS] 工作区有缺失/不一致项"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
