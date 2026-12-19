import asyncio
import os
from dotenv import load_dotenv, find_dotenv
from aiogram.filters import CommandStart
from aiogram import Bot, Dispatcher, types

load_dotenv(find_dotenv())


bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer(
        "Привет! Я бот по опросу кем тебе лучше всего стать в сфере IT!"
    )


@dp.message()
async def echo(message: types.Message):

    await message.answer(message.text)
    await message.reply(message.text)


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


asyncio.run(main())
