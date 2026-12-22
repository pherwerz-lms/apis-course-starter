from datetime import date
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from shop.db import SessionDep
from shop.models import Customer, Job
from shop.schemas import JobChange, JobIn, JobOut, JobPage, Status

# TODO: let nobody in without a good token: dependencies=[Depends(current_user)]
router = APIRouter(prefix="/jobs", tags=["jobs"])


def find(job_id: int, session: Session) -> Job:
    job = session.get(Job, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail=f"There is no job {job_id}")
    return job


@router.get("", response_model=JobPage)
def list_jobs(
    session: SessionDep,
    status: Status | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    wanted = select(Job)
    if status is not None:
        wanted = wanted.where(Job.status == status)
    total = session.scalar(select(func.count()).select_from(wanted.subquery())) or 0
    items = session.scalars(wanted.order_by(Job.id).limit(limit).offset(offset)).all()
    return {"items": items, "total": total, "next_offset": offset + limit if offset + limit < total else None}


@router.get("/{job_id}", response_model=JobOut)
def read_job(job_id: int, session: SessionDep):
    return find(job_id, session)


@router.post("", status_code=201, response_model=JobOut)
def add_job(data: JobIn, session: SessionDep):
    if session.get(Customer, data.customer_id) is None:
        raise HTTPException(status_code=404, detail=f"There is no customer {data.customer_id}")
    job = Job(status="waiting", received_on=date.today(), **data.model_dump())
    session.add(job)
    session.commit()
    return job


@router.patch("/{job_id}", response_model=JobOut)
def change_job(job_id: int, data: JobChange, session: SessionDep):
    job = find(job_id, session)
    for name, value in data.model_dump(exclude_unset=True).items():
        setattr(job, name, value)
    session.commit()
    return job


@router.delete("/{job_id}", status_code=204)
def delete_job(job_id: int, session: SessionDep) -> None:
    session.delete(find(job_id, session))
    session.commit()
