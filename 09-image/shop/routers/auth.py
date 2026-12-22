from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from shop.db import SessionDep
from shop.models import Customer, User
from shop.schemas import Registration, Token, UserOut
from shop.security import UserDep, hash_password, make_token, right_password

router = APIRouter(prefix="/auth", tags=["accounts"])


@router.post("/register", status_code=201, response_model=UserOut)
def register(data: Registration, session: SessionDep):
    customer = Customer(name=data.name, phone=data.phone, town=data.town)
    try:
        session.add(customer)
        session.flush()
        user = User(email=data.email.lower(), password_hash=hash_password(data.password), customer_id=customer.id)
        session.add(user)
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="This email or phone number is already registered") from None
    return user


@router.post("/login", response_model=Token)
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep):
    user = session.scalar(select(User).where(User.email == form.username.lower()))
    if not right_password(form.password, user) or user is None:
        raise HTTPException(status_code=401, detail="Wrong email or password", headers={"WWW-Authenticate": "Bearer"})
    return Token(access_token=make_token(user))


@router.get("/me", response_model=UserOut)
def read_me(user: UserDep):
    return user
