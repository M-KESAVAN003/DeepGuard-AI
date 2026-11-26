#!/usr/bin/env bash
# Linux/macOS setup. Usage: bash scripts/setup.sh [python-executable]
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${1:-python3}"

"$PY" - <<'PYCHK'
import sys
if not ((3, 10) <= sys.version_info[:2] <= (3, 12)):
    sys.exit(f"Python {sys.version.split()[0]} is not supported. Use 3.10-3.12 (3.11 recommended).")
PYCHK

[ -d .venv ] || "$PY" -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install --upgrade pip wheel
pip install -r requirements.txt
pip check
python scripts/verify_environment.py
echo "Activate later with:  source .venv/bin/activate"
