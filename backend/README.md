# QuantForge API

Initial FastAPI service scaffold. This is the first application layer; portfolio, market-data and research endpoints will be added behind the versioned API.

## Local setup

From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r backend/requirements.txt
```

Run the API:

```bash
cd backend
uvicorn app.main:app --reload
```

Open:
- API docs: http://127.0.0.1:8000/docs
- Liveness: http://127.0.0.1:8000/api/v1/health

Run tests from the repository root:

```bash
cd backend
$env:PYTHONPATH="."  # PowerShell; on macOS/Linux: export PYTHONPATH=.
pytest
```

The health route checks only that the API process responds. Dependency readiness checks will be introduced when database and cache connections are wired in.
