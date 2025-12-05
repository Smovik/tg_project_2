from aiogram import Bot, Dispatcher
from app.handlers.task import router
from app.main.database import engine
from app.models.task import Base
import asyncio
from dotenv import load_dotenv
import os


# Загружаем переменные из .env файла
load_dotenv()


# Получаем токен
TOKEN = os.getenv("TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()


async def main():

    Base.metadata.create_all(bind=engine)
    print("✓ Таблицы базы данных созданы")

    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")
