import time

from fastapi import BackgroundTasks, FastAPI

app = FastAPI()


def write_receipt(job_id: int) -> None:
    """Stands for something slow, such as sending an email."""
    time.sleep(3)
    with open("receipts.txt", "a", encoding="utf-8") as file:
        file.write(f"Receipt for job {job_id}\n")


# TODO: write the receipt in the background, so that the caller does not wait for it.
@app.post("/jobs/{job_id}/receipt", status_code=202)
def send_receipt(job_id: int) -> dict:
    write_receipt(job_id)
    return {"message": "The receipt is on its way"}
