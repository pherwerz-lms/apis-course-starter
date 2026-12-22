from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from models import Customer, Job

engine = create_engine("sqlite:///shop.db")

with Session(engine) as session:
    # TODO 1: how many jobs have the status "finished"? Print the number.
    # TODO 2: the names of the customers in Yaba, sorted by name, in one line: A, B, C
    # TODO 3: read customer 1 with session.get and print how many jobs this customer has, with .jobs
    # TODO 4: the job with the highest price: print the name of its customer, with .customer
    pass
