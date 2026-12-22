from datetime import date

from fastapi import APIRouter, HTTPException

from shop.schemas import JobChange, JobIn, JobOut

router = APIRouter(prefix="/jobs", tags=["jobs"])

# TODO: This dictionary forgets everything when the service stops. Take it out,
#       and use the table jobs instead. customers.py shows how it is done.
jobs: dict[int, JobOut] = {}


def find(job_id: int) -> JobOut:
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail=f"There is no job {job_id}")
    return jobs[job_id]


@router.get("", response_model=list[JobOut])
def list_jobs():
    return list(jobs.values())


@router.get("/{job_id}", response_model=JobOut)
def read_job(job_id: int):
    return find(job_id)


@router.post("", status_code=201, response_model=JobOut)
def add_job(data: JobIn):
    job = JobOut(id=len(jobs) + 1, status="waiting", price=None, received_on=date.today(), **data.model_dump())
    jobs[job.id] = job
    return job


@router.patch("/{job_id}", response_model=JobOut)
def change_job(job_id: int, data: JobChange):
    jobs[job_id] = find(job_id).model_copy(update=data.model_dump(exclude_unset=True))
    return jobs[job_id]


@router.delete("/{job_id}", status_code=204)
def delete_job(job_id: int) -> None:
    find(job_id)
    del jobs[job_id]
