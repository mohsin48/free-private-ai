param(
  [switch]$Phone,
  [int]$Port = 8080
)
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
  Write-Host "Python 3 is required. Install it from https://python.org/downloads/" -ForegroundColor Red
  exit 1
}
if (-not (Get-Command ollama -ErrorAction SilentlyContinue)) {
  Write-Host "Ollama is required. Install it from https://ollama.com/download" -ForegroundColor Red
  exit 1
}
try { Invoke-RestMethod "http://127.0.0.1:11434/api/tags" -TimeoutSec 3 | Out-Null }
catch { Write-Host "Ollama does not appear to be running. Open the Ollama app first." -ForegroundColor Yellow }
$env:PORT = "$Port"
if ($Phone) { $env:PHONE_MODE = "1" } else { $env:PHONE_MODE = "0" }
Write-Host ""
Write-Host "Starting Free Private AI..." -ForegroundColor Magenta
python app.py
