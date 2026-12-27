import os
import subprocess
import sys
from pathlib import Path

import pytest

from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.main import app


PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")

if not TEST_DATABASE_URL:
    raise ValueError("TEST_DATABASE_URL is not configured")

if make_url(TEST_DATABASE_URL).database != "finsight_test":
    raise ValueError("Tests must use the finsight_test database")


test_engine = create_engine(
    TEST_DATABASE_URL,
    echo=False
)


@pytest.fixture(scope="session", autouse=True)
def setup_database():

    try:
        with test_engine.connect() as connection:

            database_name = connection.scalar(
                text("SELECT current_database()")
            )

            if database_name != "finsight_test":
                raise RuntimeError("Incorrect test database")

        subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"],
            cwd=PROJECT_ROOT,
            env={
                **os.environ,
                "DATABASE_URL": TEST_DATABASE_URL
            },
            check=True
        )

        yield

    finally:
        test_engine.dispose()


@pytest.fixture
def db_session():

    with test_engine.connect() as connection:

        transaction = connection.begin()

        session = Session(
            bind=connection,
            join_transaction_mode="create_savepoint"
        )

        try:
            yield session

        finally:
            session.close()
            transaction.rollback()


@pytest.fixture
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.pop(get_db, None)