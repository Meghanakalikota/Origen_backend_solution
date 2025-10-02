# OriGen Backend (FastAPI + SQLAlchemy async)

Clean, production-ready baseline for a backend technical test. It includes a small domain (`Item`) with full CRUD,
pagination, search, sorting, validation, tests, containerization, linting/formatting, and CI.

## Quick start

### 1) Local (dev)
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip
pip install -r requirements.txt
uvicorn app.main:app --reload
# open http://localhost:8000/docs
```

### 2) Run tests
```bash
pytest -q
```

### 3) Docker
```bash
docker build -t origen-backend:local .
docker run --rm -p 8000:8000 origen-backend:local
```

### 4) Make targets (optional)
```bash
make fmt lint test run
```

## Project structure
```
app/
  api/
    deps.py
    v1/items.py
  core/
    config.py
    logging.py
  db/
    base.py
    session.py
  models/
    item.py
  repositories/
    item_repo.py
  schemas/
    item.py
  main.py
tests/
  test_items.py
.github/workflows/ci.yml
```

## Environment
Copy `.env.example` to `.env` and tune values as needed.
