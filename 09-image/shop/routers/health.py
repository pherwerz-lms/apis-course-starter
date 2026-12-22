from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from shop.db import SessionDep

router = APIRouter(tags=["health"])


@router.get("/health")
def read_health(session: SessionDep) -> dict[str, str]:
    try:
        session.execute(text("SELECT 1"))
    except OperationalError:
        raise HTTPException(status_code=503, detail="The database does not answer") from None
    return {"status": "ok"}
