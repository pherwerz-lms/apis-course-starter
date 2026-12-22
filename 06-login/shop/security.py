"""Passwords, tokens, and who is asking."""

from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash

from shop.db import SessionDep
from shop.models import User
from shop.settings import settings

passwords = PasswordHash.recommended()
NOBODY = passwords.hash("nobody has this password")
bearer = OAuth2PasswordBearer(tokenUrl="auth/login")


def hash_password(password: str) -> str:
    return passwords.hash(password)


def right_password(password: str, user: User | None) -> bool:
    """Takes equally long whether the account exists or not."""
    good = passwords.verify(password, user.password_hash if user else NOBODY)
    return good and user is not None


def make_token(user: User) -> str:
    ends = datetime.now(UTC) + timedelta(minutes=settings.token_minutes)
    return jwt.encode({"sub": str(user.id), "exp": ends}, settings.secret_key, algorithm="HS256")


def current_user(token: Annotated[str, Depends(bearer)], session: SessionDep) -> User:
    refused = HTTPException(status_code=401, detail="Please log in", headers={"WWW-Authenticate": "Bearer"})
    # TODO: 1. read the token with jwt.decode: the key, algorithms=["HS256"],
    #          and options={"require": ["exp", "sub"]}. For a jwt.InvalidTokenError, raise refused.
    #       2. read the user with the number in "sub" from the database. No such user: raise refused.
    #       3. return the user
    raise refused


UserDep = Annotated[User, Depends(current_user)]
