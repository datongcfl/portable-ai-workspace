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
             ".c", ".cpp", ".h", ".hpp", ".cs", ".kt", ".php", ".rb", ".swift",
             ".sh", ".ps1", ".bat", ".cmd", ".sql", ".html", ".css", ".vue",
             ".svelte", ".mjs", ".cjs"}
SKIP_DIR_NAMES = {".git", "node_modules", "__pycache__", "_archive", "_backups",
                  "dist", "build", ".venv", "venv", ".pytest_cache", ".mypy_cache",
                  ".tox", "coverage", "htmlcov"}
SKIP_FILE_NAMES = {".gitkeep", ".DS_Store", "Thumbs.db"}


def root():
    """工作区根 = 脚本所在仓库根（scripts/ 的上一级），天然盘符无关。

    不信任 workspace.env 里的 WORKSPACE_ROOT（可能过期/被篡改导致扫描仓库外
    目录）；仅在其存在且不一致时给出警告，仍强制使用脚本根。
    """
    script_root = Path(__file__).parent.parent
    env = script_root / "workspace.env"
    if env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            if line.startswith("WORKSPACE_ROOT="):
                v = line.split("=", 1)[1].strip()
                if v and Path(v).resolve() != script_root.resolve():
                    print(f"[WARN] workspace.env 根路径与脚本所在仓库不一致，已忽略: {v}")
                break
    return script_root


def main():
    root_dir = root()
    print(f"体检工作区: {root_dir}")
    issues = []
    warnings = []
    for f in sorted(root_dir.rglob("*")):
        try:
            if not f.is_file():
                continue
        except OSError as e:
            warnings.append(f"无法访问 {f}: {e}")
            continue
        try:
            rel = f.relative_to(root_dir)
        except ValueError:
            warnings.append(f"无法计算相对路径: {f}")
            continue
        # 用相对路径判断 SKIP，避免上级目录名恰好命中而误跳过整个工作区
        if f.name in SKIP_FILE_NAMES or any(part in SKIP_DIR_NAMES for part in rel.parts):
            continue
        try:
            size = f.stat().st_size
        except OSError as e:
            warnings.append(f"无法读取大小: {rel} ({e})")
            continue
        suffix = f.suffix.lower()
        if suffix in CODE_EXTS:
            try:
                with open(f, encoding="utf-8", errors="ignore") as fh:
                    lines = sum(1 for _ in fh)
            except OSError as e:
                warnings.append(f"无法读取源码: {rel} ({e})")
                continue
            if lines > 800:
                issues.append(f"RED   源码超硬上限(>800行): {rel} ({lines} 行)")
            elif lines > 400:
                issues.append(f"YELLOW 源码超软上限(>400行): {rel} ({lines} 行)")
        elif suffix in (".md", ".markdown") and size > 50 * 1024:
            issues.append(f"ORANGE Markdown 超 50KB: {rel} ({size // 1024} KB)")
        elif suffix not in CODE_EXTS and size > 1024 * 1024:
            issues.append(f"RED   大文件超 1MB: {rel} ({size // 1024 // 1024} MB)")
    if warnings:
        print(f"\n发现 {len(warnings)} 个读取警告：")
        for w in warnings:
            print("  " + w)
    if issues:
        print(f"\n发现 {len(issues)} 个膨胀问题：")
        for i in issues:
            print("  " + i)
        return 1
    print("\nOK 无膨胀问题")
    return 0


if __name__ == "__main__":
    sys.exit(main())
