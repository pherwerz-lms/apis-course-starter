"""What the tests share: an empty test database, a client, and three people."""

import os

# This must stand before the first import from shop, because the settings are read there.
os.environ["DATABASE_URL"] = os.environ.get(
    "TEST_DATABASE_URL", "postgresql+psycopg://postgres:practice@localhost:5432/shop_test"
)
os.environ["SECRET_KEY"] = "only-for-the-tests-and-at-least-32-bytes"

from collections.abc import Iterator
from datetime import date

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from shop.db import engine, get_session
from shop.main import app
from shop.models import Base, Customer, Job, User
from shop.security import make_token


@pytest.fixture(scope="session")
def tables() -> None:
    """Makes the tables once, before the first test."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)


@pytest.fixture
def session(tables: None) -> Iterator[Session]:
    """A session whose work is taken back after the test, even what was committed."""
    with engine.connect() as connection:
        outer = connection.begin()
        with Session(connection, join_transaction_mode="create_savepoint") as session:
            yield session
        outer.rollback()


@pytest.fixture
def client(session: Session) -> Iterator[TestClient]:
    app.dependency_overrides[get_session] = lambda: session
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()


def add_customer(session: Session, name: str, phone: str) -> Customer:
    customer = Customer(name=name, phone=phone, town="Yaba")
    session.add(customer)
    session.flush()
    return customer


def log_in(session: Session, email: str, role: str, customer: Customer | None) -> dict[str, str]:
    """Makes an account and returns the header that shows who is asking."""
    user = User(email=email, password_hash="not used", role=role, customer_id=customer.id if customer else None)
    session.add(user)
    session.commit()
    return {"Authorization": f"Bearer {make_token(user)}"}


@pytest.fixture
def kemi(session: Session) -> dict[str, str]:
    return log_in(session, "kemi@example.com", "staff", None)


@pytest.fixture
def amina_customer(session: Session) -> Customer:
    return add_customer(session, "Amina Yusuf", "08005550101")


@pytest.fixture
def amina(session: Session, amina_customer: Customer) -> dict[str, str]:
    return log_in(session, "amina@example.com", "customer", amina_customer)


@pytest.fixture
def chidi(session: Session) -> dict[str, str]:
    return log_in(session, "chidi@example.com", "customer", add_customer(session, "Chidi Nwosu", "08005550102"))


@pytest.fixture
def job(session: Session, amina_customer: Customer) -> Job:
    """One repair. It belongs to Amina."""
    job = Job(
        customer_id=amina_customer.id,
        device="phone",
        problem="Cracked screen",
        status="waiting",
        received_on=date(2026, 5, 4),
    )
    session.add(job)
    session.commit()
    return job
