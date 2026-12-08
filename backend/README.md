# Suhaya API (initial scaffold)

## Local setup

Use Python 3.11 or newer.

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Health check: `GET http://127.0.0.1:8000/health`

Interactive API docs: `http://127.0.0.1:8000/docs`

## Pregnancy progress endpoint

`POST /v1/pregnancy/progress`

Example request:

```json
{
  "lmp_date": "2026-01-01",
  "as_of_date": "2026-01-18"
}
```

The endpoint returns elapsed gestational weeks/days and a 280-day LMP-based estimated due date. The caller supplies the calculation date so results are deterministic. It does not currently store patient data, authenticate users, or support clinician-confirmed EDDs. Do not use with real patient information.

## Tests

```bash
pip install -r requirements.txt
pytest
```
