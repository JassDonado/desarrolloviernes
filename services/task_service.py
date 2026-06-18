from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models.task_model import Task
from repositories.task_repository import TaskRepository
from schemas.task_schema import TaskCreate, TaskUpdate


class TaskService:

    def __init__(self, db: Session):
        self.repository = TaskRepository(db)

    def create_task(self, task_data: TaskCreate, user_id: int):

        task = Task(
            title=task_data.title,
            description=task_data.description,
            priority=task_data.priority,
            status="pendiente",
            user_id=user_id
        )

        return self.repository.create(task)

    def get_tasks(self, user_id: int):
        return self.repository.get_all_by_user(user_id)

    def get_task(self, task_id: int, user_id: int):

        task = self.repository.get_by_id(task_id)

        if not task:
            raise HTTPException(
                status_code=404,
                detail="Tarea no encontrada"
            )

        if task.user_id != user_id:
            raise HTTPException(
                status_code=403,
                detail="No autorizado"
            )

        return task

    def update_task(
        self,
        task_id: int,
        user_id: int,
        task_data: TaskUpdate
    ):

        task = self.get_task(task_id, user_id)

        if task_data.title is not None:
            task.title = task_data.title

        if task_data.description is not None:
            task.description = task_data.description

        if task_data.priority is not None:
            task.priority = task_data.priority

        if task_data.status is not None:
            task.status = task_data.status

        self.repository.update()

        return task

    def delete_task(self, task_id: int, user_id: int):

        task = self.get_task(task_id, user_id)

        self.repository.delete(task)

        return {"message": "Tarea eliminada"}