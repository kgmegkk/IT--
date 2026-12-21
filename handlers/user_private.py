from aiogram import F, types, Router
from aiogram.filters import CommandStart, Command

user_private_router = Router()


@user_private_router.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer("Привет!")


@user_private_router.message(Command("menu"))
async def menu_cmd(message: types.Message):
    await message.answer("Вот меню")


@user_private_router.message(Command("about"))
async def about_cmd(message: types.Message):
    await message.answer(
        "Я телеграмм бот, который поможет тебе выбрать специальность в IT!"
    )


# @user_private_router.message((F.text.contains('пап')) | (F.text.lower() == 'папа рэпер'))
# async def about_cmd(message: types.Message):
# await message.answer(
# "Я телеграмм бот, который поможет тебе выбрать специальность в IT!"
# )


@user_private_router.message()
async def ost_cmd(message: types.Message):
    await message.answer("Введите команду")
