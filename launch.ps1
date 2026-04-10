Write-Host "--- INITIALIZING ABHIMANYU ---" -ForegroundColor Cyan
docker-compose up -d

Write-Host "--- LAUNCHING OLLAMA ---" -ForegroundColor Red
Start-Process powershell -ArgumentList "-NoExit", "-Command", "ollama run llama3"

Write-Host "--- LAUNCHING API ---" -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd abhimanu; .\abhimanu1\Scripts\activate; python -m uvicorn app.main:app --reload"

Write-Host "--- LAUNCHING WORKER ---" -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd abhimanu; .\abhimanu1\Scripts\activate; celery -A app.tasks:celery worker --loglevel=info --pool=solo"

Write-Host "--- LAUNCHING DASHBOARD ---" -ForegroundColor Blue
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd abhimanyu-ui; npm run dev"
