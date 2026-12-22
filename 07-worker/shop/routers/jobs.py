from datetime import date
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from shop.db import SessionDep
from shop.models import Customer, Job, User
from shop.schemas import JobChange, JobIn, JobOut, JobPage, Status
from shop.security import StaffDep, UserDep

router = APIRouter(prefix="/jobs", tags=["jobs"])


def find(job_id: int, session: Session, user: User) -> Job:
    """The job, if it exists and this user may see it. To all others it looks as if it were not there."""
    job = session.get(Job, job_id)
    if job is None or (user.role != "staff" and job.customer_id != user.customer_id):
        raise HTTPException(status_code=404, detail=f"There is no job {job_id}")
    return job


@router.get("", response_model=JobPage)
def list_jobs(
    session: SessionDep,
    user: UserDep,
    status: Status | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    wanted = select(Job)
    if user.role != "staff":
        wanted = wanted.where(Job.customer_id == user.customer_id)
    if status is not None:
        wanted = wanted.where(Job.status == status)
    total = session.scalar(select(func.count()).select_from(wanted.subquery())) or 0
    items = session.scalars(wanted.order_by(Job.id).limit(limit).offset(offset)).all()
    return {"items": items, "total": total, "next_offset": offset + limit if offset + limit < total else None}


@router.get("/{job_id}", response_model=JobOut)
def read_job(job_id: int, session: SessionDep, user: UserDep):
    return find(job_id, session, user)


@router.post("", status_code=201, response_model=JobOut)
def add_job(data: JobIn, session: SessionDep, staff: StaffDep):
    if session.get(Customer, data.customer_id) is None:
        raise HTTPException(status_code=404, detail=f"There is no customer {data.customer_id}")
    job = Job(status="waiting", received_on=date.today(), **data.model_dump())
    session.add(job)
    session.commit()
    return job


@router.patch("/{job_id}", response_model=JobOut)
def change_job(job_id: int, data: JobChange, session: SessionDep, staff: StaffDep):
    job = find(job_id, session, staff)
    for name, value in data.model_dump(exclude_unset=True).items():
        setattr(job, name, value)
    session.commit()
    return job


@router.delete("/{job_id}", status_code=204)
def delete_job(job_id: int, session: SessionDep, staff: StaffDep) -> None:
    session.delete(find(job_id, session, staff))
    session.commit()
