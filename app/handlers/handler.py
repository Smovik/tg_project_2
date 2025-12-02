from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram import Router, F
from aiogram import types
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from app.keyboards import create_delete_keyboard
from database import add_task, delete_task
from database import get_all_tasks
from database import get_recent_tasks


class Reg(StatesGroup):
    task = State()


import keyboards as kb

router = Router()


@router.message(CommandStart())
async def cm_start(message: types.Message):
    await message.answer("Выбери кнопку", reply_markup=kb.kbshka)


@router.message(F.text == "📝 Записать задачу")
async def task(message: types.Message, state: FSMContext):
    await state.update_data(task=message.text)
    await state.set_state(Reg.task)
    await message.answer("Введите задачу")


@router.message(Reg.task)
async def ready_task(message: types.Message, state: FSMContext):
    task_text = message.text
    user_id = message.from_user.id
    add_task(user_id, task_text)
    await message.answer("Задача сохранена!")
    await state.clear()


@router.message(F.text == "📄 Показать все задачи")
async def show_all_tasks(message: Message):
    tasks = get_all_tasks(user_id=message.from_user.id)
    result = ""
    for i in range(len(tasks)):
        task_number = i + 1
        task = tasks[i]
        result += f"{task_number}. {task.text} ({task.created_at.strftime("%Y-%m-%d %H:%M")})\n"

    if not result:
        print("Список задач пуст")
    else:
        await message.answer(result)


@router.message(F.text == "🗑️ Удалить задачу")
async def show_task(message: types.Message):
    user_id = message.from_user.id
    keyboard = create_delete_keyboard(user_id)
    await message.answer("Выберите кнопку", reply_markup=keyboard)


@router.callback_query(F.data.startswith("delete_"))
async def delete_task_callback(callback: CallbackQuery):
    user_id = callback.from_user.id
    recent_tasks = get_recent_tasks(user_id)
    task_index = int(callback.data.split("_")[1])
    recent_task = recent_tasks[task_index]
    delete_task(recent_task.id)
    recent_tasks = get_recent_tasks(user_id)
    new_keyboard = create_delete_keyboard(user_id)
    await callback.message.edit_reply_markup(reply_markup=new_keyboard)
    await callback.answer("задача удалена", show_alert=True)
