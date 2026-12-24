from aiogram import F, types, Router
from aiogram.filters import or_f, CommandStart, Command
from kbds import reply

user_private_router = Router()


@user_private_router.message(CommandStart())
async def start1_cmd(message: types.Message):
    await message.answer("Привет, я бот опросник в IT", reply_markup=reply.start_kb)


# @user_private_router.message(
# or_f(
# CommandStart(),
# F.text.lower().contains("старт"),
# F.text.lower().contains("запуск"),
# )
# )
async def start_cmd(message: types.Message):
    await message.answer("Привет!")


@user_private_router.message(
    or_f(
        Command("menu"), F.text.lower().contains("мен"), F.text.lower().contains("глав")
    )
)
@user_private_router.message(
    or_f(
        Command("about"),
        F.text.lower().contains("теб"),
        F.text.lower().contains("о бот"),
    )
)
async def about_cmd(message: types.Message):
    await message.answer(
        "Я телеграмм бот, который поможет тебе выбрать специальность в IT!"
    )


@user_private_router.message(
    or_f(
        Command("test about"),
        F.text.lower().contains("Про сам тест"),
        F.text.lower().contains("тес"),
    )
)
async def about_cmd1(message: types.Message):
    await message.answer(
        "В тесте будет 6 вопросов, в которых будут спрашивать чем тебе больше нравится заниматься в IT. По итогу теста тебе будет результат какая специальность тебе больше подойдет и почему ",
        reply_markup=reply.del_kbd,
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
