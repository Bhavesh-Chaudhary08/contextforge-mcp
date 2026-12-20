
$ErrorActionPreference = "Stop"

Write-Host "`n====================================" -ForegroundColor Cyan
Write-Host "   ContextForge MCP Setup" -ForegroundColor Cyan
Write-Host "====================================`n" -ForegroundColor Cyan

# Check Python
Write-Host "[1/5] Checking Python..." -ForegroundColor Yellow

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python is not installed or not available in PATH. Install Python 3.12+ first."
}

python --version

# Create virtual environment
Write-Host "`n[2/5] Creating virtual environment..." -ForegroundColor Yellow

if (-not (Test-Path ".venv")) {
    python -m venv .venv
}
else {
    Write-Host "Virtual environment already exists. Skipping."
}

# Locate virtual environment Python
$PythonExe = Join-Path (Get-Location) ".venv\Scripts\python.exe"

if (-not (Test-Path $PythonExe)) {
    throw "Virtual environment Python executable was not found."
}

# Upgrade pip
Write-Host "`n[3/5] Upgrading pip..." -ForegroundColor Yellow

& $PythonExe -m pip install --upgrade pip

# Install project and development dependencies
Write-Host "`n[4/5] Installing ContextForge..." -ForegroundColor Yellow

& $PythonExe -m pip install -e ".[dev]"

# Verify installation
Write-Host "`n[5/5] Verifying installation..." -ForegroundColor Yellow

& $PythonExe -c "from contextforge.mcp.server import mcp; print('ContextForge MCP installed successfully:', mcp.name)"

Write-Host "`n====================================" -ForegroundColor Green
Write-Host " Setup completed successfully!" -ForegroundColor Green
Write-Host "====================================" -ForegroundColor Green

Write-Host "`nTo start ContextForge MCP, run:" -ForegroundColor Cyan
Write-Host ".\.venv\Scripts\python.exe -m contextforge.mcp.server"
