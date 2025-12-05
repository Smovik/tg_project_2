from datetime import datetime
from app.models.task import Task, User  # ← ТОЛЬКО модели!
from app.main.database import Session


def add_task(user_id: int, task_text: str):
    with Session() as session:
        new_task = Task(user_id=user_id, text=task_text, created_at=datetime.now())
        session.add(new_task)
        session.commit()


def get_all_tasks(user_id: int):
    with Session() as session:
        tasks = session.query(Task).filter(Task.user_id == user_id).all()
        return tasks


def get_recent_tasks(user_id: int):
    with Session() as session:
        recent_tasks = (
            session.query(Task)
            .filter(Task.user_id == user_id)
            .order_by(Task.created_at.desc())
            .limit(5)
        )
        return recent_tasks.all()


def delete_task(task_id: int):
    with Session() as session:
        session.query(Task).filter(Task.id == task_id).delete()
        session.commit()


def get_or_create_user(telegram_id: int):
    with Session() as session:
        user = session.query(User).filter(User.telegram_id == telegram_id).first()
        if user:
            return user
        else:
            user = User(telegram_id=telegram_id, created_at=datetime.now())
            session.add(user)
            session.commit()
            session.refresh(user)
            session.expunge(user)
            return user
