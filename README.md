# Portable AI Workspace（便携 AI 工作区）

> **便携 AI 工作区模板**——盘符无关、防垃圾膨胀、跨电脑记忆接续。适用于 Windows（需已安装 Python 与 PowerShell）。

## 一句话

把「项目代码 + 知识库 + AI 规则 + 记忆机制」装进一个 U 盘，**换电脑后重新跑一次 init 就能接着干**，AI 靠 memory-bank 接续上下文，不用从头重教。

## 解决什么问题（AI 小白的真实痛点）

| 痛点 | 本模板的解法 |
|---|---|
| **换电脑就乱**：路径写死盘符，换机全失效 | 盘符无关：规则全用相对路径 + `init` 自动生成 `workspace.env` |
| **AI 产出垃圾**：文件越攒越多、源码越写越长 | 反膨胀红线（源码 800 行上限、Markdown 50KB）+ 体检脚本 |
| **每次重教 AI**：换了会话/电脑就忘了做到哪 | `memory-bank/` 6 文件，AI 进场先读，跨会话接续 |
| **不知道从哪开始** | 双击 `init.bat` → 输出接续指引（读 AGENTS → 读 env → 读 memory-bank） |

## 快速开始

前置条件：Windows 10/11（自带 PowerShell），已安装 Python 3.8+。

1. 把整个文件夹放进 U 盘（或任何地方）
2. 双击 **`init.bat`**（内部调用 PowerShell 生成 `workspace.env`，自动适配当前盘符）
3. 对 AI 说：**「读 AGENTS.md，按接续指引开工」**

> 换电脑 / 移动目录后，必须重新双击一次 `init.bat`，让 `workspace.env` 指向新路径。

## 目录结构

```
portable-ai-workspace/          ← 工作区根（U 盘里）
├── AGENTS.md                   AI 的根规约（盘符无关）
├── init.bat / init.ps1         双击初始化（生成 workspace.env）
├── workspace.env               初始化生成（记录根路径，AI 进场读）
├── VERSION                      模板版本号
├── memory-bank/                记忆模板（6 文件，AI 跨会话接续）
├── rules/
│   ├── anti-bloat.md           反膨胀红线
│   └── usage.md                使用手册
├── scripts/
│   ├── check_anti_bloat.py     反膨胀体检（查超长文件/超长源码）
│   └── check_workspace.py      工作区健康检查
├── projects/                   你的项目放这里（每个项目独立 git）
├── knowledge/                  知识库放这里
├── shared/                     跨项目共享脚本/模板
├── workflows/                  AI 任务/审查/交接记录
└── _logs/ _backups/ _archive/ _tmp/   日志/备份/归档/临时
```

## 核心机制

1. **盘符无关**：`AGENTS.md` 里不写盘符，AI 进场先读 `workspace.env` 里的 `WORKSPACE_ROOT` 得知根路径。
2. **反膨胀**：`scripts/check_anti_bloat.py` 扫描超长源码、超大文档，超过红线就提醒。
3. **记忆接续**：`memory-bank/activeContext.md` 写"现在在做什么"，`progress.md` 写"做完了什么"，AI 每次开工先读这两个。

## 适合谁

- 用 AI 写代码/做项目，但被"文件乱、垃圾多、换电脑就断片"困扰的人
- 想在多台电脑（家里/公司/U盘）之间切换的 AI 用户

## 已知限制

- 仅支持 Windows；macOS/Linux 需用 PowerShell 7 手动运行 `init.ps1`。
- 依赖本机已安装 Python 3.8+（体检脚本用）。
- `.ps1` 首次运行可能受 PowerShell 执行策略限制；`init.bat` 已用 `-ExecutionPolicy Bypass` 规避。
- 移动目录或换电脑后，必须重新运行 `init`。

## 许可证

MIT
