"""Makes shop.db new, with your tables, and puts the supplied rows into it."""

from datetime import date
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from models import Base, Customer, Job
from rows import CUSTOMERS, JOBS

Path("shop.db").unlink(missing_ok=True)
engine = create_engine("sqlite:///shop.db")
Base.metadata.create_all(engine)

with Session(engine) as session:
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
    session.commit()

print(f"{len(CUSTOMERS)} customers and {len(JOBS)} jobs are in shop.db")
