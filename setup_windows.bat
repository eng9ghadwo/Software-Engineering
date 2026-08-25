@echo off
setlocal
echo [1/4] Creating virtual environment...
py -m venv .venv
call .venv\Scripts\activate
echo [2/4] Installing requirements...
python -m pip install --upgrade pip
pip install -r requirements.txt
if not exist .env copy environment.template .env >nul
echo [3/4] Environment file created if it did not exist.
echo [4/4] Next: Edit .env, run PostgreSQL commands from README, then execute:
echo         python manage.py migrate
echo         python manage.py seed_sada
echo         python manage.py createsuperuser
echo         python manage.py runserver
pause

