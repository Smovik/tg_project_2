import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.task import Base

# Получаем абсолютный путь к папке database
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "tasks.db")

# Создаём папку database, если её нет
os.makedirs(BASE_DIR, exist_ok=True)

# Создаём engine с правильным путём
engine = create_engine(
    f"sqlite:///{DB_PATH}",
    connect_args={
        "check_same_thread": False
    },  # Важно для SQLite в многопоточных приложениях
)

# Создаём фабрику сессий
Session = sessionmaker(bind=engine)

# СОЗДАЁМ ТАБЛИЦЫ В БАЗЕ ДАННЫХ
Base.metadata.create_all(bind=engine)

# Для отладки можно добавить:
print(f"База данных создана: {DB_PATH}")
print(f"Таблицы созданы: {Base.metadata.tables.keys()}")
