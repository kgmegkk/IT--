import asyncio
import os
from dotenv import load_dotenv
from aiogram.filters import CommandStart

load_dotenv()
from aiogram import Bot, Dispatcher, types

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer(
        "Привет! Я бот по опросу кем тебе лучше всего стать в сфере IT!"
    )


@dp.message()
async def echo(message: types.Message):
    text = message.text
    if text in ["Привет", "привет", "Hi", "hello", "hi"]:
        await message.answer("Привет)")
    elif text in ["Пока", "пока", "покеда", "goodbye", "до свидания", "До свидания"]:
        await message.answer("Пока)")
    else:
        await message.answer(message.text)


async def main():
    await dp.start_polling(bot)


asyncio.run(main())
