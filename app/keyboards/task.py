import aiogram.types
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


from app.repositories.task import get_recent_tasks

kbshka = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📝 Записать задачу"),
            KeyboardButton(text="📄 Показать все задачи"),
            KeyboardButton(text="🗑️ Удалить задачу"),
        ]
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите действие",
)


def create_delete_keyboard(user_id: int):
    tasks = get_recent_tasks(user_id)
    buttons = []
    for i, task in enumerate(tasks):
        button = InlineKeyboardButton(
            text=f"{i+1}. {task.text}", callback_data=f"delete_{i}"
        )
        buttons.append([button])

    return InlineKeyboardMarkup(inline_keyboard=buttons)
