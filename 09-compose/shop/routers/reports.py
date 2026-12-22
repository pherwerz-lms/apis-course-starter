from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select

from shop.db import SessionDep
from shop.models import Customer, Report, Task
from shop.schemas import ReportIn, TaskOut
from shop.security import staff_only

router = APIRouter(prefix="/reports", tags=["reports"], dependencies=[Depends(staff_only)])


@router.post("", status_code=202, response_model=TaskOut)
def order_report(data: ReportIn, session: SessionDep):
    """Only writes down what is to be done. The worker does it."""
    if session.get(Customer, data.customer_id) is None:
        raise HTTPException(status_code=404, detail=f"There is no customer {data.customer_id}")
    task = Task(kind="report", customer_id=data.customer_id)
    session.add(task)
    session.commit()
    return task


@router.get("/{task_id}")
def read_report(task_id: int, session: SessionDep) -> dict:
    task = session.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=f"There is no report {task_id}")
    text = session.scalar(select(Report.text).where(Report.task_id == task_id))
    return {"id": task.id, "status": task.status, "attempts": task.attempts, "text": text}
