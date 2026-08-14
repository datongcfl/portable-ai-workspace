# 使用手册

## 快速开始
1. 双击 init.bat 初始化
2. 对 AI 说「读 AGENTS.md，按接续指引开工」

## 日常
- 项目放 projects/，每个项目独立 git
- 知识放 knowledge/
- 收工前让 AI 更新 memory-bank/progress.md

## 体检
- 反膨胀体检：python scripts/check_anti_bloat.py
- 健康检查：python scripts/check_workspace.py
- 例外白名单：仓库根建 `.anti-bloat-allowlist`，每行一个路径或 glob（`#` 开头是注释），命中的文件跳过体检

## 常见问题（排障）

1. **双击 init.bat 没反应或闪退**
   → 确认是 Windows 10/11；右键「以管理员身份运行」重试。仍不行就打开 cmd，切到本目录手动跑 `powershell -NoProfile -ExecutionPolicy Bypass -File init.ps1` 看报错。

2. **提示 Python 未安装 / 找不到 python**
   → 到 python.org 装 Python 3.8+，安装时勾选「Add python.exe to PATH」，装完重开终端。

3. **体检报 workspace.env 根路径与仓库不一致**
   → 你移动过目录或换过电脑。重新双击一次 init.bat 生成新路径即可。

4. **运行 .ps1 被 PowerShell 执行策略阻止**
   → init.bat 已带 `-ExecutionPolicy Bypass`，用 init.bat 就不会遇到；手动跑时加 `powershell -ExecutionPolicy Bypass -File init.ps1`。

5. **PowerShell 里中文显示乱码**
   → 用最新版 init.ps1（UTF-8 BOM）；Windows PowerShell 5.1 只认 BOM。旧系统建议升级到 PowerShell 7。
