from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime

Base = declarative_base()


class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    text = Column(String)
    created_at = Column(DateTime)


engine = create_engine("sqlite:///tasks.db")
Base.metadata.create_all(engine)  # создаст таблицы
Session = sessionmaker(bind=engine)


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

def delete_task_new(task_id: int):
    return "idi nahuy"