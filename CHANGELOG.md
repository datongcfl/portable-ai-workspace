# 变更记录

## v0.2.1（P2/P3 完善）

- 反膨胀体检区分硬/软上限：只有硬上限（源码>800行 / 大文件>1MB / Markdown>50KB）返回退出码 1，软上限（>400行）与读取警告只提示、不失败（避免 CI 把"提醒"当"失败"）。
- 源码文件也检查字节大小（抓"行数少但单行巨大"的文件）。
- 支持例外白名单：仓库根 `.anti-bloat-allowlist`，每行一个路径或 glob，命中跳过（显式、可审计）。
- memory-bank 六个模板补示例、「不要写什么」提示、更新时间/维护者字段，并区分 projectbrief/productContext、systemPatterns/techContext 的职责。
- 使用手册新增「常见问题（排障）」5 条（Python 未安装 / env 路径过期 / 执行策略 / 中文乱码等）。

## v0.2.0（修复版）

本次修复由 Codex 独立审查驱动，重点解决「盘符无关」核心机制在边界情况下的失效与安全隐患。

### 修复（按严重程度）

- **P0 命令注入**：`init.bat` 原来把 `%ROOT%` 直接展开进命令，目录名含 `&`/`()` 会破坏命令结构。改为纯 ASCII、只负责安全调用 `init.ps1`，全部逻辑移入 PowerShell。
- **P1 写错目录**：`init.bat` 原来 `> workspace.env` 写到当前目录而非脚本目录。现由 `init.ps1` 用脚本自身路径定位，写到脚本目录。
- **P1 编码矛盾**：`init.bat` 原为 GBK 却 `chcp 65001`，中文提示乱码。现 bat 纯 ASCII；`init.ps1` 存为 UTF-8 with BOM，兼容 Windows PowerShell 5.1。
- **P1 信任 env**：`check_anti_bloat.py` 原无条件信任 `workspace.env` 的根路径，可能扫描仓库外目录。现强制用脚本根，env 仅作一致性校验。
- **P1 健康检查覆盖不足**：`check_workspace.py` 原只查少量路径是否存在。现区分文件/目录，覆盖 README/VERSION/init.ps1/rules/scripts/shared/workflows 等，并校验 env 根路径一致、记忆模板非空。
- **P1 .gitignore 缺敏感文件**：补充 `.env*`、密钥、证书、数据库、日志、本地目录等规则。
- **P1 权威顺序**：`AGENTS.md` 明确安全红线与根规则不可被项目规则/记忆覆盖，区分「指令权威」与「事实权威」。
- **P1 README 夸大**：删除「任何电脑/30 秒/无缝切换」等表述，写明 Windows+Python 前置条件、移动后重跑 init、已知限制。
- **P1 缺 VERSION**：新增 `VERSION` 文件，与 AGENTS.md「版本事实只认 VERSION」自洽。

### 其它

- `check_anti_bloat.py`：SKIP 改用相对路径判断、`.gitkeep` 与目录名分离、`open` 用 `with`、补充源码扩展名、异常统一列为警告。
