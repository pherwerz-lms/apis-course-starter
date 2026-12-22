from fastapi import FastAPI, HTTPException

app = FastAPI()

jobs = {
    1: {"id": 1, "device": "phone", "problem": "Cracked screen", "status": "waiting", "price": None},
    2: {"id": 2, "device": "laptop", "problem": "Will not start", "status": "waiting", "price": None},
}
next_id = 3


def find(job_id: int) -> dict:
    """The job with this number, or a 404 for the caller."""
    # TODO: raise HTTPException with status 404 and the detail "There is no job 99"
    #       (with the number that was asked for) if it is not there.
    return jobs[job_id]


@app.get("/jobs")
def list_jobs():
    return {"jobs": list(jobs.values())}


# TODO: GET /jobs/{job_id}      200, the job
# TODO: POST /jobs              201, the new job. The body has "device" and "problem".
#                               The service adds the id, the status "waiting" and the price None.
# TODO: PATCH /jobs/{job_id}    200, the job after the change. The body has only what changes.
# TODO: DELETE /jobs/{job_id}   204, no body
