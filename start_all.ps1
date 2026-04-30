# Start both the offline Flask website server and the FastAPI diagnostics backend

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Definition
$desktopPath = $scriptPath

Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host "Starting MedAgentBoard Unified Platform..." -ForegroundColor Cyan
Write-Host "=========================================================" -ForegroundColor Cyan

# 1. Start FastAPI Backend (Port 8000)
Write-Host "Starting FastAPI Backend (Port 8000)..." -ForegroundColor Yellow
$backendPath = Join-Path $desktopPath "aiml-main\backend"
Start-Process -FilePath "uvicorn" -ArgumentList "app.main:app", "--host", "0.0.0.0", "--port", "8000" -WorkingDirectory $backendPath

# 2. Start Flask Server (Port 5000)
Write-Host "Starting Flask Server (Port 5000)..." -ForegroundColor Yellow
Start-Process -FilePath "python" -ArgumentList "app.py" -WorkingDirectory $desktopPath

Write-Host "All services started." -ForegroundColor Green
Write-Host "Unified Website running at: http://127.0.0.1:5000" -ForegroundColor Green
Write-Host "Diagnostic Backend running at: http://127.0.0.1:8000" -ForegroundColor Green
Write-Host "Press any key to exit this script (servers will continue running in new windows)..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
