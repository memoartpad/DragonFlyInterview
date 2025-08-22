from __future__ import annotations

from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from crud.task import get_all_tasks, create_task, update_task, delete_task
from db.session import get_db
from schemas.tasks import TaskCreate, TaskRead, TaskUpdate

DB_DEP = Annotated[Session, Depends(get_db)]

# Add prefix "/task" for all endpoints here
router = APIRouter(prefix="/task")


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task_api(taskObj: TaskCreate, db: DB_DEP) -> TaskRead:
    newTask = create_task(db, taskObj)
    return TaskRead.model_validate(newTask)

@router.get("/all", response_model=List[TaskRead])
def list_tasks_api(db: DB_DEP) -> list[TaskRead]:
    items = get_all_tasks(db)
    return [TaskRead.model_validate(i) for i in items]

@router.patch("/{task_id}", response_model=TaskRead)
def update_task_api(task_id: int, taskObj: TaskUpdate, db: DB_DEP) -> TaskRead:
    obj = update_task(
        db,
        task_id,
        taskObj
    )
    if obj is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskRead.model_validate(obj)

@router.delete("/{task_id}", status_code=status.HTTP_200_OK)
def delete_task_api(task_id: int, db: DB_DEP) -> dict:
    status = delete_task(db, task_id)
    if not status:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"msg": "Task deleted successfully"}