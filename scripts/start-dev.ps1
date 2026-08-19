$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$backendDir = Join-Path $root 'backend'
$frontendDir = Join-Path $root 'frontend'

Write-Host '正在启动 Mini BME-Hub 后端与前端...'

$backendProcess = Start-Process -FilePath 'python' -ArgumentList 'run.py' -WorkingDirectory $backendDir -PassThru
Start-Sleep -Seconds 2

$frontendProcess = Start-Process -FilePath 'npm' -ArgumentList 'run dev -- --host 0.0.0.0 --port 4177' -WorkingDirectory $frontendDir -PassThru

Write-Host "后端进程 PID: $($backendProcess.Id)"
Write-Host "前端进程 PID: $($frontendProcess.Id)"
Write-Host '访问地址: http://127.0.0.1:4177'
Write-Host '说明: 端口 4177 为演示页面端口，后端默认监听 5002。'
