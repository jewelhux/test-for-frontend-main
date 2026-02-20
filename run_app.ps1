param(
  [string]$BackendUrl = "http://localhost:8000"
)

$env:BACKEND_URL = $BackendUrl

Write-Host "Starting backend + frontend with BACKEND_URL=$BackendUrl"
docker compose up --build -d

Write-Host "Frontend: http://localhost:3000"
Write-Host "Backend docs: http://localhost:8000/docs"
