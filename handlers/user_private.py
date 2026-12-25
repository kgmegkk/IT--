from aiogram import F, types, Router
from aiogram.filters import or_f, CommandStart, Command
from aiogram.fsm.context import FSMContext
from kbds.reply import start_kb1
from aiogram.types import ReplyKeyboardRemove

# from kbds import reply

user_private_router = Router()


@user_private_router.message(
    or_f(
        CommandStart(),
        F.text.lower().contains("старт"),
        F.text.lower().contains("запуск"),
    )
)
async def start_cmd(message: types.Message):
    await message.answer("Привет, я бот опросник в IT")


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
    or_f(Command("test_about"), F.text.lower().contains("о тесте"))
)
async def about_cmd2(message: types.Message):
    await message.answer(
        "В тесте будет 6 вопросов, в которых будут спрашивать, чем тебе больше нравится заниматься в IT. "
        "По итогу теста тебе будет результат...",
        # reply_markup=reply.del_kbd
    )


@user_private_router.message(
    or_f(
        Command("test_start"),
        F.text.lower().contains("тест"),
        F.text.lower().contains("запуск"),
    )
)
async def start_cmd2(message: types.Message):
    await message.answer(
        "В тесте будет 6 вопросов. Ты готов?",
        reply_markup=start_kb1.as_markup(resize_keyboard=True),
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
