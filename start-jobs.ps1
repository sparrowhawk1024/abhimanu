Write-Host "--- STARTING ALL ABHIMANYU SERVICES IN SAME TERMINAL ---" -ForegroundColor Cyan

$root = $PSScriptRoot
if (-not $root) { $root = Get-Location }

Write-Host "Starting Ollama..." -ForegroundColor Red
Start-Job -Name "Ollama" -ScriptBlock { ollama run dolphin3:8b }

Write-Host "Starting API..." -ForegroundColor Yellow
Start-Job -Name "API" -ScriptBlock {
    param($dir)
    Set-Location "$dir\abhimanu"
    .\abhimanu1\Scripts\python.exe -m uvicorn app.main:app --reload
} -ArgumentList $root

Write-Host "Starting Worker..." -ForegroundColor Green
Start-Job -Name "Worker" -ScriptBlock {
    param($dir)
    Set-Location "$dir\abhimanu"
    .\abhimanu1\Scripts\python.exe -m celery -A app.tasks worker --loglevel=info --pool=solo
} -ArgumentList $root

Write-Host "Starting UI..." -ForegroundColor Blue
Start-Job -Name "UI" -ScriptBlock {
    param($dir)
    Set-Location "$dir\abhimanyu-ui"
    npm run dev
} -ArgumentList $root

Write-Host "`nAll 4 services are running in background jobs!" -ForegroundColor Green
Write-Host "----------------------------------------------------" -ForegroundColor Cyan
Write-Host "  Frontend Dashboard : http://localhost:5173" -ForegroundColor Yellow
Write-Host "  Backend API Docs   : http://localhost:8000/docs" -ForegroundColor Yellow
Write-Host "  Ollama API         : http://localhost:11434" -ForegroundColor Yellow
Write-Host "----------------------------------------------------" -ForegroundColor Cyan
Write-Host "To view jobs:  Get-Job" -ForegroundColor Gray
Write-Host "To view logs:  Receive-Job -Name API -Keep  (or UI / Worker / Ollama)" -ForegroundColor Gray
Write-Host "To stop all:   Stop-Job *; Remove-Job *" -ForegroundColor Red
