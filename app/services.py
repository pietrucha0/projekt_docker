from .models import Task
from . import db
from sqlalchemy.exc import SQLAlchemyError

class TaskService:

    @staticmethod
    def create_task(data: dict) -> Task:
        task = Task(**data)
        try:
            db.session.add(task)
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            raise
        return task

    @staticmethod
    def get_all_tasks():
        return Task.query.order_by(Task.created_at.desc()).all()

    @staticmethod
    def get_task(task_id: int):
        return Task.query.get_or_404(task_id)

    @staticmethod
    def update_task(task_id: int, changes: dict):
        task = Task.query.get_or_404(task_id)
        for k, v in changes.items():
            if hasattr(task, k) and k not in ['task_id', 'created_at', 'user_id']:
                setattr(task, k, v)
        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            raise
        return task

    @staticmethod
    def delete_task(task_id: int):
        task = Task.query.get_or_404(task_id)
        try:
            db.session.delete(task)
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            raise
        return True
