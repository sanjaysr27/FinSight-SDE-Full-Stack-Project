# FinSight-SDE-Full-Stack-Project-
To be renamed later to FinSight or something cooler. I am building this repository for two main reasons - to effectively learn Full Stack by actual implementations, and as a Software project for my Internship drive

Have to expand .gitignore to other softwares like nodejs and docker related files.

# FinSight — Portfolio Analytics Platform

FinSight is a full-stack portfolio analytics platform designed to help users manage investment portfolios and gain insights into their investments.

## Tech Stack

- **Backend:** Python, FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Frontend:** Coming soon
- **Analytics:** Coming soon

## Project Structure

```text
FinSight-SDE-Full-Stack-Project/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── init_db.py
├── frontend/
├── analytics/
├── tests/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Features Implemented

### Portfolio Management API

- Create a portfolio
- Retrieve all portfolios
- Retrieve a portfolio by ID
- Update an existing portfolio
- Delete a portfolio
- Input validation using Pydantic
- Appropriate HTTP status codes and error handling
- PostgreSQL persistence using SQLAlchemy

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/sanjaysr27/FinSight-SDE-Full-Stack-Project.git
cd FinSight-SDE-Full-Stack-Project
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named `finsight` and a PostgreSQL user with permission to access it.

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/finsight
```

Replace `USERNAME` and `PASSWORD` with your PostgreSQL credentials.

### 5. Initialize the database

```bash
python -m backend.init_db
```

### 6. Start the FastAPI server

```bash
uvicorn backend.main:app --reload
```

### 7. Access the API documentation

Open:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/portfolios` | Create portfolio |
| GET | `/portfolios` | Retrieve all portfolios |
| GET | `/portfolios/{portfolio_id}` | Retrieve portfolio by ID |
| PUT | `/portfolios/{portfolio_id}` | Update portfolio |
| DELETE | `/portfolios/{portfolio_id}` | Delete portfolio |

## Current Development Status

- [x] FastAPI backend setup
- [x] Portfolio CRUD endpoints
- [x] Pydantic validation and error handling
- [x] PostgreSQL database integration
- [x] SQLAlchemy ORM models
- [x] Database persistence verification
- [ ] Frontend development
- [ ] Portfolio analytics engine
- [ ] Testing suite
- [ ] Deployment

## License

To be determined.
