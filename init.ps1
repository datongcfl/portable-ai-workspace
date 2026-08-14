# 便携 AI 工作区 - 初始化脚本（PowerShell 版，盘符无关）
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$EnvContent = "WORKSPACE_ROOT=$Root`r`nGENERATED_AT=$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')`r`n"
# UTF8 无 BOM 写入，避免 BOM 前缀导致解析失败（与 init.bat 生成的编码保持一致）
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