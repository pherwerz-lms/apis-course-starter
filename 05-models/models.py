from datetime import date

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True)
    # TODO name:  text of at most 80 characters
    # TODO phone: text of at most 20 characters, unique
    # TODO town:  text of at most 40 characters
    # TODO jobs:  the list of this customer's jobs (a relationship)


class Job(Base):
    __tablename__ = "jobs"

    id: Mapped[int] = mapped_column(primary_key=True)
    # TODO customer_id: a foreign key to customers.id
    # TODO device, problem, status: text (20, 200 and 20 characters)
    # TODO urgent:      true or false, false if nothing is said
    # TODO price:       a whole number, may be missing
    # TODO received_on: a date
    # TODO customer:    the customer this job belongs to (a relationship)
