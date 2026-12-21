from aiogram import F, types, Router
from aiogram.filters import CommandStart, Command

user_private_router = Router()


@user_private_router.message(CommandStart())
@user_private_router.message(
    F.text.lower().contains("старт") | F.text.lower().contains("запуск")
)
async def start_cmd(message: types.Message):
    await message.answer("Привет!")


@user_private_router.message(Command("menu"))
@user_private_router.message(
    F.text.lower().contains("меню") | F.text.lower().contains("глав")
)
async def menu_cmd(message: types.Message):
    await message.answer("Вот меню")


@user_private_router.message(
    Command("about")
    @ user_private_router.message(
        F.text.lower().contains("о боте") | F.text.lower().contains("обо мне")
    )
)
async def about_cmd(message: types.Message):
    await message.answer(
        "Я телеграмм бот, который поможет тебе выбрать специальность в IT!"
    )


# @user_private_router.message((F.text.lower().contains('о боте')) | (F.text.lower().contains('обо мне'))
# async def about_cmd(message: types.Message):
#  await message.answer(
#     "Я телеграмм бот, который поможет тебе выбрать специальность в IT!"
# )


@user_private_router.message()
async def ost_cmd(message: types.Message):
    if message.text is None:
        await message.answer("Я понимаю только текст, введите команду")
    else:
        await message.answer("Введите команду или похожее на команду")
