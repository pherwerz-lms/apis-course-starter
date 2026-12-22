"""Does the work that waits in the table tasks: python -m shop.worker"""

import logging
import signal
import time
from datetime import timedelta

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from shop.db import engine
from shop.models import Job, Report, Task

LEASE = timedelta(seconds=10)  # A task that takes longer than this counts as abandoned.
MAX_ATTEMPTS = 3
log = logging.getLogger("shop.worker")
stopping = False


def stop(number: int, frame: object) -> None:
    """Ctrl+C or docker stop: finish the task at hand, then end."""
    global stopping
    stopping = True


def claim(session: Session) -> Task | None:
    """Takes the oldest task that is due, or one whose worker has disappeared."""
    task = session.scalar(
        select(Task)
        .where(Task.status.in_(["queued", "running"]), Task.not_before <= func.now())
        .order_by(Task.id)
        .limit(1)
        .with_for_update(skip_locked=True)
    )
    if task is not None:
        task.status = "running"
        task.attempts += 1
        task.not_before = func.now() + LEASE
    session.commit()
    return task


def make_report(session: Session, task: Task) -> None:
    """Stands for slow work: it needs two seconds. Doing it twice does no harm."""
    time.sleep(2)
    jobs = session.scalars(select(Job).where(Job.customer_id == task.customer_id).order_by(Job.id)).all()
    text = f"{len(jobs)} repairs, {sum(job.price or 0 for job in jobs)} naira"
    session.execute(
        insert(Report).values(task_id=task.id, text=text).on_conflict_do_nothing(index_elements=["task_id"])
    )


def work(session: Session, task: Task) -> None:
    try:
        make_report(session, task)
        task.status = "done"
        task.error = None
    except Exception as error:
        log.exception("a task has failed")
        session.rollback()
        task.error = str(error)
        task.status = "failed" if task.attempts >= MAX_ATTEMPTS else "queued"
        task.not_before = func.now() + timedelta(seconds=2**task.attempts)
    session.commit()


def main() -> None:
    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)
    print("The worker is waiting for tasks", flush=True)
    while not stopping:
        with Session(engine) as session:
            task = claim(session)
            if task is None:
                time.sleep(0.5)
                continue
            print(f"task {task.id}: try {task.attempts}", flush=True)
            work(session, task)
            print(f"task {task.id}: {task.status}", flush=True)
    print("The worker has stopped", flush=True)


if __name__ == "__main__":
    main()
