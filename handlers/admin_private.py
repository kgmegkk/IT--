from aiogram import F, types, Router
from aiogram.filters import or_f, CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from kbds.reply import start_kb1
from aiogram.types import ReplyKeyboardRemove
from kbds.inline import kb1, kb2, kb3, kb4, kb5, kb6
from handlers.states import texts, Survey
from handlers.database import init_db, save_result, get_profession, get_stats
import os

admin_private_router = Router()

init_db()
Admin = int(os.getenv("ADMIN_ID", "0"))


def calculate_result(data: dict) -> str:
    scores = {
        "analyst": 0,
        "product": 0,
        "project": 0,
        "sales": 0,
    }

    for value in data.values():
        for role in scores:
            if role in value:
                scores[role] += 1

    best = max(scores, key=scores.get)

    return best


@admin_private_router.message(Command("stats"))
async def stats_cmd(message: types.Message):
    await message.answer(f"DEBUG: my_id={message.from_user.id}, Admin={Admin}")
    if str(message.from_user.id) != Admin:
        await message.answer("Эта команда только для администратора.")
        return

    rows = get_stats()
    if not rows:
        await message.answer("Пока нет данных.")
        return

    text = "\n".join(f"{r}: {count}" for r, count in rows)
    await message.answer(f"Статистика по профессиям:\n{text}")


@admin_private_router.message(StateFilter("*"), Command("отмена"))
@admin_private_router.message(StateFilter("*"), F.text.casefold() == "отмена")
async def otm(message: types.Message, state: FSMContext):

    curent_state = await state.get_state()

    if curent_state is None:
        return
    await state.clear()
    await message.answer("Действия отменены", reply_markup=ReplyKeyboardRemove())


@admin_private_router.message(StateFilter("*"), Command("назад"))
@admin_private_router.message(StateFilter("*"), F.text.casefold() == "назад")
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


@admin_private_router.message(Survey.start, F.text.lower() == "да")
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


@admin_private_router.message(Survey.start, F.text.lower() == "нет")
async def net(message: types.Message, state: FSMContext):
    await message.answer(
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


@admin_private_router.callback_query(Survey.q3, F.data.startswith("q3_"))
async def answer3(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_reply_markup(reply_markup=None)
    await state.update_data(q3=callback.data)
    await callback.message.answer(
        "Вопрос 4: Какой школьный или учебный формат работы тебе ближе?",
        reply_markup=kb4,
    )
    await state.set_state(Survey.q4)
    await callback.answer()


@admin_private_router.callback_query(Survey.q4, F.data.startswith("q4_"))
async def answer4(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(q4=callback.data)
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        "Вопрос 5: От чего ты получишь главный кайф в конце рабочего месяца?",
        reply_markup=kb5,
    )
    await state.set_state(Survey.q5)
    await callback.answer()


@admin_private_router.callback_query(Survey.q5, F.data.startswith("q5_"))
async def answer5(callback: types.CallbackQuery, state: FSMContext):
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

    result_key = calculate_result(data)

    save_result(
        callback.from_user.id, callback.from_user.username or "unknown", result_key
    )
    name, why = get_profession(result_key)

    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        f"Твой результат: {name}\n\nПочему тебе это подойдёт:\n{why}"
    )
    await state.clear()
    await callback.answer()
