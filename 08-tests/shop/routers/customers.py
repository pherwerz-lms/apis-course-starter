from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from shop.db import SessionDep
from shop.models import Customer
from shop.schemas import CustomerIn, CustomerOut
from shop.security import staff_only

router = APIRouter(prefix="/customers", tags=["customers"], dependencies=[Depends(staff_only)])


@router.get("", response_model=list[CustomerOut])
def list_customers(session: SessionDep):
    return session.scalars(select(Customer).order_by(Customer.id))


@router.get("/{customer_id}", response_model=CustomerOut)
def read_customer(customer_id: int, session: SessionDep):
    customer = session.get(Customer, customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail=f"There is no customer {customer_id}")
    return customer


@router.post("", status_code=201, response_model=CustomerOut)
def add_customer(data: CustomerIn, session: SessionDep):
    customer = Customer(**data.model_dump())
    session.add(customer)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="This phone number is already registered") from None
    return customer
