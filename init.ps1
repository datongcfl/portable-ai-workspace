# 便携 AI 工作区 - 初始化脚本（PowerShell 版，盘符无关）
# 本文件必须保存为 UTF-8 with BOM，Windows PowerShell 5.1 才能正确读取中文。
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$EnvContent = "WORKSPACE_ROOT=$Root`r`nGENERATED_AT=$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')`r`n"
# 生成的 workspace.env 用 UTF-8 无 BOM（Python 侧用 utf-8-sig 读取兼容）
[System.IO.File]::WriteAllText((Join-Path $Root "workspace.env"), $EnvContent, (New-Object System.Text.UTF8Encoding($false)))
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  便携 AI 工作区 - 初始化完成" -ForegroundColor Cyan
Write-Host "  工作区根：$Root"
Write-Host "  已生成 workspace.env"
Write-Host "  AI 接续指引："
Write-Host "  1. 读 AGENTS.md"
Write-Host "  2. 读 workspace.env 确认根路径"
Write-Host "  3. 读 memory-bank 的 activeContext.md 接上上下文"
Write-Host "============================================" -ForegroundColor Cyan
