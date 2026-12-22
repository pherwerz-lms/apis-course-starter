from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


# TODO: JobIn, what a client may send to POST /jobs
#       device: "phone", "tablet" or "laptop"
#       problem: 3 to 200 characters

# TODO: JobChange, what a client may send to PATCH /jobs/{job_id}. Both may be left out.
#       status: "waiting", "in progress" or "finished"
#       price: a whole number above 0


class Job(BaseModel):
    """What the service sends back."""

    id: int
    device: str
    problem: str
    status: str
    price: int | None


jobs = {
    1: Job(id=1, device="phone", problem="Cracked screen", status="waiting", price=None),
    2: Job(id=2, device="laptop", problem="Will not start", status="waiting", price=None),
}
next_id = 3


def find(job_id: int) -> Job:
    """The job with this number, or a 404 for the caller."""
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail=f"There is no job {job_id}")
    return jobs[job_id]


@app.get("/jobs")
def list_jobs() -> list[Job]:
    return list(jobs.values())


@app.get("/jobs/{job_id}")
def read_job(job_id: int) -> Job:
    return find(job_id)


@app.post("/jobs", status_code=201)
def add_job(data: dict) -> Job:  # TODO: take a JobIn
    global next_id
    job = Job(id=next_id, device=data["device"], problem=data["problem"], status="waiting", price=None)
    jobs[next_id] = job
    next_id += 1
    return job


@app.patch("/jobs/{job_id}")
def change_job(job_id: int, data: dict) -> Job:  # TODO: take a JobChange
    job = find(job_id)
    changed = job.model_copy(update=data)  # TODO: only the fields that were sent
    jobs[job_id] = changed
    return changed
