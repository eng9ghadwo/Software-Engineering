#!/usr/bin/env bash
set -euo pipefail
echo "[1/4] Creating virtual environment..."
python3 -m venv .venv
source .venv/bin/activate
echo "[2/4] Installing requirements..."
python -m pip install --upgrade pip
pip install -r requirements.txt
if [ ! -f .env ]; then cp environment.template .env; fi
echo "[3/4] Environment file created if it did not exist."
echo "[4/4] Next: Edit .env, run PostgreSQL commands from README, then execute:"
echo "        python manage.py migrate"
echo "        python manage.py seed_sada"
echo "        python manage.py createsuperuser"
echo "        python manage.py runserver"

