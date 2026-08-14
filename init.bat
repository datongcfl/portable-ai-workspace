@echo off
setlocal
chcp 65001 >nul
rem ============================================
rem  便携 AI 工作区 - 初始化脚本（盘符无关）
rem ============================================
set "ROOT=%~dp0"
set "ROOT=%ROOT:~0,-1%"
> workspace.env echo WORKSPACE_ROOT=%ROOT%
>> workspace.env echo GENERATED_AT=%date% %time%
echo.
echo ============================================
echo   便携 AI 工作区 - 初始化完成
echo ============================================
echo   工作区根：%ROOT%
echo   已生成 workspace.env（AI 进场读它即可）
echo.
echo   AI 接续指引（把下面三行发给 AI）：
echo   1. 读 AGENTS.md
echo   2. 读 workspace.env 确认根路径
echo   3. 读 memory-bank\activeContext.md 接上上下文
echo ============================================
pause