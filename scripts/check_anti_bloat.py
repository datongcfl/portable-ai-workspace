# -*- coding: utf-8 -*-
"""反膨胀体检：扫描工作区超长文件/超大文档。

红线（rules/anti-bloat.md）：
- 源码单文件 800 行硬上限，400 行软上限
- Markdown 超过 50 KB
- 非源码文件超过 1 MB

退出码：只有硬上限（源码>800行 / 大文件>1MB / Markdown>50KB）返回 1；
软上限（源码>400行）与读取警告只打印、返回 0（避免 CI 把"提醒"当"失败"）。

例外：仓库根放 `.anti-bloat-allowlist`，每行一个相对路径或 glob（# 开头为注释），
命中则跳过。显式、可审计、进 git。

用法: python scripts/check_anti_bloat.py
"""
import fnmatch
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


def load_allowlist(root_dir: Path):
    """读取仓库根的 .anti-bloat-allowlist（可选），返回 glob 模式列表。"""
    allow = root_dir / ".anti-bloat-allowlist"
    if not allow.exists():
        return []
    return [ln.strip() for ln in allow.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.strip().startswith("#")]


def main():
    root_dir = root()
    allowlist = load_allowlist(root_dir)
    print(f"体检工作区: {root_dir}")
    errors = []    # 硬上限 → 返回 1
    warnings = []  # 软上限 / 读取警告 → 只提示，返回 0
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
        rel_str = rel.as_posix()
        # 用相对路径判断 SKIP，避免上级目录名恰好命中而误跳过整个工作区
        if f.name in SKIP_FILE_NAMES or any(part in SKIP_DIR_NAMES for part in rel.parts):
            continue
        if any(fnmatch.fnmatch(rel_str, pat) for pat in allowlist):
            continue
        try:
            size = f.stat().st_size
        except OSError as e:
            warnings.append(f"无法读取大小: {rel} ({e})")
            continue
        suffix = f.suffix.lower()
        # 所有文件（含源码）统一先查字节大小，抓"行数少但单行巨大"的文件
        if size > 1024 * 1024:
            errors.append(f"RED   大文件超 1MB: {rel} ({size // 1024 // 1024} MB)")
            continue
        if suffix in CODE_EXTS:
            try:
                with open(f, encoding="utf-8", errors="ignore") as fh:
                    lines = sum(1 for _ in fh)
            except OSError as e:
                warnings.append(f"无法读取源码: {rel} ({e})")
                continue
            if lines > 800:
                errors.append(f"RED   源码超硬上限(>800行): {rel} ({lines} 行)")
            elif lines > 400:
                warnings.append(f"YELLOW 源码超软上限(>400行): {rel} ({lines} 行)")
        elif suffix in (".md", ".markdown") and size > 50 * 1024:
            errors.append(f"ORANGE Markdown 超 50KB: {rel} ({size // 1024} KB)")
    if warnings:
        print(f"\n警告（不影响退出码）：")
        for w in warnings:
            print("  " + w)
    if errors:
        print(f"\n发现 {len(errors)} 个硬性问题：")
        for e in errors:
            print("  " + e)
        return 1
    print("\nOK 无膨胀问题")
    return 0


if __name__ == "__main__":
    sys.exit(main())
