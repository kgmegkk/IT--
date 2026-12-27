from aiogram import F, types, Router
from aiogram.filters import or_f, CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State
from kbds.reply import start_kb1
from aiogram.types import ReplyKeyboardRemove
from handlers.states import Survey, texts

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


@user_private_router.message(or_f(Command("about"), F.text.lower().contains("о тесте")))
async def about_cmd(message: types.Message):
    await message.answer(
        "В тесте будет 6 вопросов, в которых будут спрашивать, чем тебе больше нравится заниматься в IT. "
        "По итогу теста тебе будет результат...",
        # reply_markup=reply.del_kbd
    )


@user_private_router.message(
    or_f(
        Command("test"),
        F.text.lower().contains("тест"),
        F.text.lower().contains("запуск"),
    )
)
async def start_cmd2(message: types.Message, state: FSMContext):
    await message.answer(
        "В тесте будет 6 вопросов. Ты готов?",
        reply_markup=start_kb1.as_markup(resize_keyboard=True),
    )
    await state.set_state(Survey.start)


@user_private_router.message(StateFilter("*"), Command("отмена"))
@user_private_router.message(StateFilter("*"), F.text.casefold() == "отмена")
async def otm(message: types.Message, state: FSMContext):

    curent_state = await state.get_state()

    if curent_state is None:
        return
    await state.clear()
    await message.answer("Действия отменены", reply_markup=ReplyKeyboardRemove())


@user_private_router.message(StateFilter("*"), Command("назад"))
@user_private_router.message(StateFilter("*"), F.text.casefold() == "назад")
async def otm1(message: types.Message, state: FSMContext):

    curent_state = await state.get_state()

    if curent_state == Survey.q1:
        await message.answer(
            'Предыдущего шага нету, если вы хотите польностью выйти введите команду "отмена"'
        )
        return

    previous = None
    for step in Survey.__all_states__:
        if step.state == curent_state:
            await state.set_state(previous)
            await message.answer(
                f"Вы вернулись на прошлый шаг \n {texts[previous.state]} "
            )
            return
        previous = step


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
