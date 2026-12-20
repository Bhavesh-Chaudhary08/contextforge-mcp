
#!/usr/bin/env bash

set -e

echo ""
echo "===================================="
echo "       ContextForge MCP Setup"
echo "===================================="
echo ""

# Check Python
echo "[1/5] Checking Python..."

if command -v python3 >/dev/null 2>&1; then
    PYTHON=python3
elif command -v python >/dev/null 2>&1; then
    PYTHON=python
else
    echo "Python is not installed or not available in PATH."
    exit 1
fi

$PYTHON --version

# Create virtual environment
echo ""
echo "[2/5] Creating virtual environment..."

if [ ! -d ".venv" ]; then
    $PYTHON -m venv .venv
else
    echo "Virtual environment already exists. Skipping."
fi

# Locate virtual environment Python
PYTHON_EXE=".venv/bin/python"

if [ ! -f "$PYTHON_EXE" ]; then
    echo "Virtual environment Python executable was not found."
    exit 1
fi

# Upgrade pip
echo ""
echo "[3/5] Upgrading pip..."

"$PYTHON_EXE" -m pip install --upgrade pip

# Install project
echo ""
echo "[4/5] Installing ContextForge..."

"$PYTHON_EXE" -m pip install -e ".[dev]"

# Verify installation
echo ""
echo "[5/5] Verifying installation..."

"$PYTHON_EXE" -c "from contextforge.mcp.server import mcp; print('ContextForge MCP installed successfully:', mcp.name)"

echo ""
echo "===================================="
echo " Setup completed successfully!"
echo "===================================="

echo ""
echo "To start ContextForge MCP, run:"
echo "./.venv/bin/python -m contextforge.mcp.server"
