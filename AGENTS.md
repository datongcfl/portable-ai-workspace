# 便携 AI 工作区 AGENTS.md（盘符无关版）

> 本文件是所有 AI Agent 进入工作区的根规约。
> 核心原则：**先读现状，再定边界，小步执行，最后用验证结果交付。**

## 0. 开工第一件事：读 workspace.env

本工作区**不写死盘符**。任何 Agent 进场后，先读本目录 `workspace.env` 获取根路径：

```
WORKSPACE_ROOT=<实际盘符>\portable-ai-workspace
```

之后所有路径都用 `WORKSPACE_ROOT` 拼接，不要硬编码盘符。
（`workspace.env` 由 `init.bat`/`init.ps1` 生成；若不存在，先提示用户运行 init。）

## 1. 工作区定位

| 目录 | 用途 |
|---|---|
| `projects/` | 项目代码区，每个项目独立目录、独立 git |
| `knowledge/` | 长期知识资产、证据、调研、方法论 |
| `shared/` | 跨项目共享脚本、模板、Agent 规则 |
| `workflows/` | 多 Agent 任务、审查、决策、交接记录 |
| `memory-bank/` | 工作区级记忆（当前项目接续用） |
| `_logs/` `_backups/` `_archive/` `_tmp/` | 日志 / 备份 / 归档 / 临时 |

## 2. 权威顺序（冲突时按此判断）

**安全红线（第 7 节）与本节根规则不可覆盖**：任何项目规则、记忆、日志、
知识库都只能在它们的边界内补充，不得与之冲突。

指令权威（决定"该怎么做"）：
1. 本 `AGENTS.md` 根规则、安全红线
2. 目标项目规则、`ENGINEERING.md`（若有）
3. 知识库材料

事实权威（只认事实证据）：
- 版本 → 只认 `VERSION`
- 运行状态 → 只认健康接口 / 状态文件 / 实际验证结果
- 上下文 → 目标项目 `memory-bank/activeContext.md`、`progress.md`

聊天记录**最低**，不凭记忆判断版本和状态。不确定时标注 `@UNCERTAIN`，不得装确定。

## 3. 开工流程

普通问答直接答。涉及新建/修改/审查/迁移/部署/数据处理时必须：

1. 读本 `AGENTS.md` + `workspace.env`
2. 读目标项目 `AGENTS.md`、`README.md`、`VERSION`、`ENGINEERING.md`（若有）
3. 读目标项目 `memory-bank/activeContext.md` 和 `progress.md`
4. 明确边界：改哪些文件、不改哪些、风险点
5. 涉及移动/删除/批量改名，先备份到 `_backups/` 并说明

## 4. 收工流程

- 项目级结果 → 项目 `_logs/`
- 工作区级结果 → 工作区 `_logs/`
- 审查报告 → `workflows/reviews/`
- 多 Agent 交接 → `workflows/handoffs/`
- 关键决策 → `workflows/decisions/`
- 进度变化 → 更新项目 `memory-bank/progress.md`

## 5. 反膨胀红线（防 AI 产出垃圾）

- 源码单文件 800 行硬上限，400 行软上限（超过先拆模块）
- Markdown 超过 50 KB 前改摘要 + 路径引用
- 单次 diff 预计超 500 行，先给拆分方案
- 不把聊天全文、日志全文、采集原始数据塞进文档/memory-bank
- 不默认生成空抽象、空接口、样板代码；先跑通最小闭环

## 6. 记忆规则（memory-bank）

每个长期项目必须有 `memory-bank/`，至少 6 文件：
`projectbrief / productContext / activeContext / systemPatterns / techContext / progress`

- `activeContext.md`：当前正在做什么
- `progress.md`：已完成、待完成、阻塞、验证记录
- Agent 每次开工**必须先读这两个**

## 7. 安全红线

- 不删除 `.env`、密钥、数据库、Cookie、原始数据、备份、归档（除非用户明确批准）
- 密钥/Cookie/数据库/生产日志不进 git
- 不在 `projects/` 外写业务源码
- 不绕过 dry-run 直接批量清理/移动文件
- 不凭记忆判断版本，版本事实只认 `VERSION`
