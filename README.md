# FinSight — Portfolio Analytics Platform

[![FinSight CI](https://github.com/sanjaysr27/FinSight-SDE-Full-Stack-Project/actions/workflows/ci.yml/badge.svg)](https://github.com/sanjaysr27/FinSight-SDE-Full-Stack-Project/actions/workflows/ci.yml)

FinSight is a full-stack investment portfolio management and analytics
platform built using FastAPI, React and PostgreSQL.

The project currently supports portfolio management through a REST API,
persistent database storage, automated backend testing and version-controlled
database migrations.

Transaction tracking, portfolio valuation, investment performance analytics
and user authentication are under development.

## Tech Stack

| Layer | Technologies |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Frontend | React, JavaScript, Vite, HTML, CSS |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database migrations | Alembic |
| Data validation | Pydantic |
| Database driver | Psycopg |
| Automated testing | Pytest, FastAPI TestClient |
| Version control | Git, GitHub |

## Implemented Features

### Portfolio Management

- Create, retrieve, replace, partially update and delete portfolios.
- Persistent storage using PostgreSQL.
- Input validation and whitespace handling.
- Rejection of unexpected request fields.
- Consistent HTTP status codes and error responses.
- Separate PUT and PATCH semantics.

### Backend Architecture

- Modular FastAPI application.
- Dedicated API routers.
- Pydantic request and response schemas.
- Service layer for portfolio operations.
- Centralised exception handling.
- Environment-based database configuration.
- Configurable SQL logging.

### Database Management

- SQLAlchemy ORM models.
- Alembic database migrations.
- Migration upgrade and downgrade verification.
- Database schema consistency checks.

### Frontend

- React application powered by Vite.
- Initial dashboard implementation.
- Original static HTML pages preserved for reference.

### Testing

- 24 automated backend tests.
- Isolated PostgreSQL test fixtures.
- CRUD endpoint coverage.
- Input validation and error handling tests.

## Project Structure

```text
FinSight-SDE-Full-Stack-Project/
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
├── backend/
│   ├── routers/
│   │   ├── __init__.py
│   │   └── portfolios.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── portfolio.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── portfolio.py
│   ├── database.py
│   ├── models.py
│   └── main.py
├── frontend/
│   ├── legacy/
│   ├── src/
│   ├── index.html
│   ├── package.json
│   └── package-lock.json
├── analytics/
├── tests/
├── .gitignore
├── alembic.ini
├── requirements.txt
├── Project_Plan.md
└── README.md
```

## Backend Architecture

| Module | Responsibility |
|---|---|
| `main.py` | Application configuration, router registration and exception handling |
| `routers/` | HTTP endpoints and request handling |
| `schemas/` | Request validation and response serialisation |
| `services/` | Business logic and database operations |
| `models.py` | SQLAlchemy database models |
| `database.py` | Database engine and session management |
| `alembic/` | Database schema migrations |

## Getting Started

### Prerequisites

- Python 3.13
- PostgreSQL
- Node.js and npm
- Git

### 1. Clone the repository

```bash
git clone https://github.com/sanjaysr27/FinSight-SDE-Full-Stack-Project.git
cd FinSight-SDE-Full-Stack-Project
```

### 2. Create and activate a Python virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install backend dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named `finsight` using a PostgreSQL
role with the required permissions.

```sql
CREATE DATABASE finsight;
```

Create a `.env` file in the project root.

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/finsight
SQL_ECHO=false
```

Replace the placeholder credentials with your PostgreSQL configuration.

Keep `.env` out of version control.

### 5. Apply database migrations

Run the following command against the newly created database.

```bash
alembic upgrade head
```

Verify the current migration revision.

```bash
alembic current
```

Check for pending schema changes.

```bash
alembic check
```

### 6. Start the backend server

```bash
python -m uvicorn backend.main:app --reload
```

Backend server: http://127.0.0.1:8000

Interactive API documentation: http://127.0.0.1:8000/docs

ReDoc documentation: http://127.0.0.1:8000/redoc

### 7. Start the frontend

Open a separate terminal from the project root.

```bash
cd frontend
npm ci
npm run dev
```

Open the local URL displayed by Vite.

### 8. Build the frontend

From the `frontend/` directory:

```bash
npm run build
```

## API Endpoints

### General

| Method | Endpoint | Description | Success |
|---|---|---|---|
| GET | `/` | Welcome message | 200 |
| GET | `/health` | Health check | 200 |

### Portfolios

| Method | Endpoint | Description | Success |
|---|---|---|---|
| POST | `/portfolios` | Create a portfolio | 201 |
| GET | `/portfolios` | Retrieve all portfolios | 200 |
| GET | `/portfolios/{portfolio_id}` | Retrieve a portfolio | 200 |
| PUT | `/portfolios/{portfolio_id}` | Replace a portfolio | 200 |
| PATCH | `/portfolios/{portfolio_id}` | Partially update a portfolio | 200 |
| DELETE | `/portfolios/{portfolio_id}` | Delete a portfolio | 204 |

## Example API Requests

### Create a portfolio

`POST /portfolios`

```json
{
  "name": "Long-Term Investments",
  "description": "Diversified equity portfolio"
}
```

Example response:

```json
{
  "id": 1,
  "name": "Long-Term Investments",
  "description": "Diversified equity portfolio"
}
```

### Replace a portfolio

`PUT /portfolios/1`

```json
{
  "name": "Growth Portfolio",
  "description": "Long-term growth investments"
}
```

### Partially update a portfolio

`PATCH /portfolios/1`

```json
{
  "name": "Updated Growth Portfolio"
}
```

PATCH preserves omitted fields. Empty update requests and explicitly
null fields are rejected.

## Error Handling

| HTTP Status | Meaning |
|---|---|
| 400 | Invalid operation, such as an empty PATCH request |
| 404 | Requested portfolio does not exist |
| 422 | Request validation failure |

## Running Automated Tests

The backend test suite uses isolated PostgreSQL fixtures.

Configure the dedicated test database according to `tests/conftest.py`
before running the tests. Keep test and development databases separate.

From the project root:

```bash
python -m pytest -v
```

For concise output:

```bash
python -m pytest -q
```

## Database Migration Workflow

After modifying SQLAlchemy models, generate a migration.

```bash
alembic revision --autogenerate -m "describe schema change"
```

Review the generated migration before applying it.

```bash
alembic upgrade head
```

Useful migration commands:

| Command | Purpose |
|---|---|
| `alembic current` | Display current database revision |
| `alembic history` | Display migration history |
| `alembic heads` | Display latest migration revisions |
| `alembic check` | Check for pending schema changes |
| `alembic upgrade head` | Apply pending migrations |
| `alembic downgrade -1` | Reverse the latest migration |

Test potentially destructive migrations against a disposable database
before applying them to an environment containing valuable data.

## Development Roadmap

- [x] FastAPI application setup
- [x] Portfolio CRUD API
- [x] Pydantic validation
- [x] PostgreSQL integration
- [x] SQLAlchemy ORM
- [x] PUT and PATCH implementation
- [x] Automated backend CRUD tests
- [x] React and Vite setup
- [x] Modular backend architecture
- [x] Alembic database migrations
- [x] React Router and reusable frontend components
- [ ] GitHub Actions continuous integration
- [ ] User authentication and JWT
- [ ] Portfolio ownership and authorisation
- [ ] Investment transaction management
- [ ] FIFO holdings and realised profit calculations
- [ ] Market price integration
- [ ] Portfolio valuation and performance analytics
- [ ] Interactive financial dashboards
- [ ] Docker containerisation
- [ ] Deployment

## License

See the repository's LICENSE file.
