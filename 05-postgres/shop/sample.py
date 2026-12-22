"""Puts the shop's customers and repairs into the database: python -m shop.sample"""

from datetime import date

from sqlalchemy.orm import Session

from shop.db import engine
from shop.models import Base, Customer, Job
from shop.rows import CUSTOMERS, JOBS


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
    session.commit()


if __name__ == "__main__":
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        fill(session)
    print(f"{len(CUSTOMERS)} customers and {len(JOBS)} jobs are in the database")
