from __future__ import annotations

from typing import Optional
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.models import Task
from schemas.tasks import TaskBase, TaskUpdate

def get_task(db: Session, task_id: int) -> Optional[Task]:
    return db.get(Task, task_id)

def get_all_tasks(db: Session) -> list[Task]:
    tasks = db.execute(select(Task).order_by(Task.id)).scalars().all()
    return list(tasks)

def create_task(db: Session, taskInfo: TaskBase) -> Task:
    newTask = Task(title=taskInfo.title, description=taskInfo.description, complete=taskInfo.complete)
    db.add(newTask)
    db.commit()
    db.refresh(newTask)
    return newTask

def update_task(
    db: Session,
    task_id: int,
    taskInfo: TaskUpdate
) -> Optional[Task]:
    task = db.get(Task, task_id)
    if task is None:
        return None
    if taskInfo.title is not None:
        task.title = taskInfo.title
    if taskInfo.description is not None:
        task.description = taskInfo.description
    if taskInfo.complete is not None:
        task.complete = taskInfo.complete
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task_id: int) -> bool:
    task = db.get(Task, task_id)
    if task is None:
        return False
    db.delete(task)
    db.commit()
    return True
