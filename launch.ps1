Write-Host "--- INITIALIZING ABHIMANYU ---" -ForegroundColor Cyan

$root = $PSScriptRoot
if (-not $root) { $root = Get-Location }

Write-Host "--- LAUNCHING OLLAMA ---" -ForegroundColor Red
Start-Process powershell -ArgumentList "-NoExit", "-Command", "ollama run dolphin3:8b"

Write-Host "--- LAUNCHING API ---" -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd `"$root\abhimanu`"; .\abhimanu1\Scripts\python.exe -m uvicorn app.main:app --reload"

Write-Host "--- LAUNCHING WORKER ---" -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd `"$root\abhimanu`"; .\abhimanu1\Scripts\python.exe -m celery -A app.tasks worker --loglevel=info --pool=solo"

Write-Host "--- LAUNCHING DASHBOARD ---" -ForegroundColor Blue
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd `"$root\abhimanyu-ui`"; npm run dev"
