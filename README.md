# Employee App

A small employee management app used as the base for an end-to-end DevOps project
(CI/CD, GitOps with ArgoCD, Kubernetes and monitoring).

## What's inside

| Part | Tech |
|---|---|
| Backend API | Python, Flask, Flask-SQLAlchemy, gunicorn |
| Database | PostgreSQL 16 |
| Frontend | HTML + JavaScript, served by nginx |
| Metrics | Prometheus (`/metrics`) |
| Tests | pytest |

## API

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Liveness check |
| GET | `/ready` | Readiness check (database reachable) |
| GET | `/employees` | List employees |
| GET | `/employees/<id>` | Get one employee |
| POST | `/employees` | Create an employee |
| PUT | `/employees/<id>` | Update an employee |
| DELETE | `/employees/<id>` | Delete an employee |
| GET | `/metrics` | Prometheus metrics |

## Run tests

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q --cov=app
```

## Run locally

```bash
docker run -d --name employee-db \
  -e POSTGRES_DB=employees -e POSTGRES_USER=employee_app -e POSTGRES_PASSWORD=devpassword \
  -p 5432:5432 -v "$(pwd)/db/init.sql:/docker-entrypoint-initdb.d/init.sql:ro" \
  postgres:16-alpine

cd backend
source .venv/bin/activate
export DB_HOST=localhost DB_PASSWORD=devpassword APP_VERSION=v1.0.0
gunicorn --bind 0.0.0.0:5000 --workers 1 --threads 4 wsgi:app
```

Then open `http://localhost:5000/employees`.
