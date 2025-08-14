# Personal Finance Tracker (Python)

A hybrid **desktop + web** project using **Tkinter, Pandas, NumPy, Matplotlib, and Django**.

## GUI Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python gui/app.py
```

## Web (Django) Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd web
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000 and upload a CSV.

## Structure
- `gui/` Tkinter app + data processing
- `web/` Minimal Django site with a simple upload + chart
- `data/sample_expenses.csv` Example dataset
- `outputs/` Generated charts and cleaned CSVs
