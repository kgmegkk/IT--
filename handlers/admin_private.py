from aiogram import F, types, Router
from aiogram.filters import or_f, CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from kbds.reply import start_kb1
from aiogram.types import ReplyKeyboardRemove
from handlers.admin_private import Survey
from kbds.inline import kb1, kb2, kb3, kb4, kb5, kb6


class Survey(StatesGroup):
    start = State()
    q1 = State()
    q2 = State()
    q3 = State()
    q4 = State()
    q5 = State()
    result = State()

    texts = {  # noqa: RUF012
        "Survey:q1": "Вопрос 1: Представь, что твоя команда делает новое приложение для доставки еды. За что ты захочешь отвечать?",
        "Survey:q2": "Вопрос 2: Какая задача на день звучит для тебя интереснее всего?",
        "Survey:q3": "Вопрос 3: Что тебя больше всего раздражает в плохо сделанных сайтах или играх?",
        "Survey:q4": "Вопрос 4: Какой школьный или учебный формат работы тебе ближе?",
        "Survey:q5": "Вопрос 5: От чего ты получишь главный кайф в конце рабочего месяца?",
        "Survey:q6": "Вопрос 6: Как ты обычно решаешь сложную проблему?",
        "Survey:result": "Твой результат...",
    }


admin_private_router = Router()


@admin_private_router(Survey.start, F.text.lower() == "да")
async def opr1(message: types.Message, state: FSMContext):
    await message.answer(
        "Убираю старое меню...",
        reply_markup=ReplyKeyboardRemove(),
    )
    await message.answer(
        "Вопрос 1: Представь, что твоя команда делает новое приложение для доставки еды. За что ты захочешь отвечать?",
        reply_markup=kb1,
    )
    await state.set_state(Survey.q1)


@admin_private_router.callback_query(Survey.start, F.data.startswith("нет"))
async def net(callback: types.Message, state: FSMContext):
    await callback.message.answer(
        "Ок, тест отменен. Возвращайся, когда будешь готов!",
        reply_markup=ReplyKeyboardRemove(),
    )
    await state.clear()


@admin_private_router.callback_query(Survey.q1, F.data.startswith("q1_"))
async def answer_q1(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(q1=callback.data)
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        "Вопрос 2: Какая задача на день звучит для тебя интереснее всего?",
        reply_markup=kb2,
    )
    await state.set_state(Survey.q2)
    await callback.answer()


@admin_private_router.callback_query(Survey.q2, F.data.startswith("q2_"))
async def answer_q2(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(q2=callback.data)
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        "Вопрос 3: Что тебя больше всего раздражает в плохо сделанных сайтах или играх?",
        reply_markup=kb3,
    )
    await state.set_state(Survey.q3)
    await callback.answer()


@admin_private_router.callback_query(Survey.q3, F.data.startwith("q3_"))
async def answer(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_reply_markup(reply_markup=None)
    await state.update_data(q3=callback.data)
    await callback.message.answer(
        "Вопрос 4: Какой школьный или учебный формат работы тебе ближе?",
        reply_markup=kb3,
    )
    await state.set_state(Survey.q4)
    await callback.answer()


@admin_private_router.callback_query(Survey.q4, F.data.startswith("q4_"))
async def opr5(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(q4=callback.data)
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        "Вопрос 5: От чего ты получишь главный кайф в конце рабочего месяца?",
        reply_markup=kb5,
    )
    await state.set_state(Survey.q5)
    await callback.answer()


@admin_private_router.callback_query(Survey.q5, F.data.startswith("q5_"))
async def opr5(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(q5=callback.data)
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        "Вопрос 6:  Как ты обычно решаешь сложную проблему?", reply_markup=kb6
    )
    await state.set_state(Survey.q6)
    await callback.answer()


@admin_private_router.callback_query(Survey.q6, F.data.startswith("q6_"))
async def res(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(q6=callback.data)
    data = await state.get_data()

    # result = calculate_result(data)

    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer("Твой результат...")
    await state.clear()
    await callback.answer()
