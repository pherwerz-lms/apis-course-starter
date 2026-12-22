"""Puts the shop's customers, repairs and three accounts into the database: python -m shop.sample"""

from datetime import date

from sqlalchemy.orm import Session

from shop.db import engine
from shop.models import Customer, Job, User
from shop.rows import CUSTOMERS, JOBS
from shop.security import hash_password

# email, role, customer. All three have the password "practice-pass".
USERS = [
    ("kemi@example.com", "staff", None),
    ("amina@example.com", "customer", 1),
    ("chidi@example.com", "customer", 2),
]


def fill(session: Session) -> None:
    session.add_all([Customer(name=name, phone=phone, town=town) for name, phone, town in CUSTOMERS])
    session.flush()
    for customer_id, device, problem, status, urgent, price, received_on in JOBS:
        job = Job(
            customer_id=customer_id,
            device=device,
            problem=problem,
            status=status,
            urgent=urgent,
            price=price,
            received_on=date.fromisoformat(received_on),
        )
        session.add(job)
        session.flush()
    for email, role, customer in USERS:
        session.add(User(email=email, password_hash=hash_password("practice-pass"), role=role, customer_id=customer))
    session.commit()


if __name__ == "__main__":
    with Session(engine) as session:
        fill(session)
    print(f"{len(CUSTOMERS)} customers, {len(JOBS)} jobs and {len(USERS)} accounts are in the database")
