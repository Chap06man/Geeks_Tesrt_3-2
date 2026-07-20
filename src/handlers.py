from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from db.users import add_user
from db.tasks import (
    add_task,
    get_tasks,
    update_task,
    delete_task,
    get_stats
)
from src.keyboards import done_keyboard


router = Router()

class TaskState(StatesGroup):
    waiting_task = State()
    waiting_done = State()
    waiting_delete = State()


# /start
@router.message(CommandStart())
async def cmd_start(message: Message):
    add_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username or "Аноним"
    )

    await message.answer(
        f"Привет, {message.from_user.first_name}! 👋\n"
        "Я помогу тебе управлять задачами."
    )


# /help
@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "/start - регистрация\n"
        "/add - добавить задачу\n"
        "/tasks - мои задачи\n"
        "/done - выполнить задачу\n"
        "/stats - статистика\n"
        "/delete - удалить задачу"
    )


# /add
@router.message(Command("add"))
async def add(message: Message, state: FSMContext):
    await state.set_state(TaskState.waiting_task)
    await message.answer("Введите название задачи:")


# сохранение задачи
@router.message(TaskState.waiting_task)
async def save_task(message: Message, state: FSMContext):

    add_task(
        user_id=message.from_user.id,
        task_name=message.text
    )

    await message.answer("✅ Задача добавлена!")

    await state.clear()


# /tasks
@router.message(Command("tasks"))
async def tasks(message: Message):

    tasks = get_tasks(message.from_user.id)

    if not tasks:
        await message.answer("У вас нет задач.")
        return


    text = "Ваши задачи:\n\n"

    for index, task in enumerate(tasks, start=1):

        status = "✅" if task["is_done"] else "⬜"

        text += (
            f"{index}. {status} {task['task_name']}\n"
        )

        if not task["is_done"]:
            await message.answer(
                text,
                reply_markup=done_keyboard
            )
            return


    await message.answer(text)



# кнопка выполнить
@router.callback_query(F.data == "done")
async def done_callback(callback: CallbackQuery):

    # тут нужно передавать id задачи
    # пример:
    # update_task(task_id, user_id)

    await callback.answer(
        "Задача выполнена!"
    )



# /done
@router.message(Command("done"))
async def done(message: Message, state: FSMContext):

    await state.set_state(TaskState.waiting_done)

    await message.answer(
        "Введите номер задачи:"
    )


@router.message(TaskState.waiting_done)
async def done_task(message: Message, state: FSMContext):

    task_id = int(message.text)

    update_task(
        task_id,
        message.from_user.id
    )

    await message.answer(
        "✅ Задача выполнена!"
    )

    await state.clear()



# /delete
@router.message(Command("delete"))
async def delete(message: Message, state: FSMContext):

    await state.set_state(TaskState.waiting_delete)

    await message.answer(
        "Введите номер задачи для удаления:"
    )


@router.message(TaskState.waiting_delete)
async def delete_task_handler(
        message: Message,
        state: FSMContext
):

    task_id = int(message.text)

    delete_task(
        task_id,
        message.from_user.id
    )

    await message.answer(
        "🗑 Задача удалена!"
    )

    await state.clear()



# /stats
@router.message(Command("stats"))
async def stats(message: Message):

    stats = get_stats(message.from_user.id)

    if not stats:
        await message.answer(
            "Статистика пустая."
        )
        return


    text = "📊 Статистика:\n"

    for row in stats:
        text += str(row) + "\n"


    await message.answer(text)

print(router)