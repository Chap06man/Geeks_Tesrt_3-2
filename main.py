import asyncio
from aiogram import Bot,Dispatcher
from config import BOT_TOKEN
#from src.handlers import router
from db.database import *


import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart



bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Бот работает ✅")


@dp.message()
async def echo(message: Message):
    await message.answer(f"Ты исал: {message.text}")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())