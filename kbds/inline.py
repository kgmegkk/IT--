from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_callback_btns(
    *,
    btns: dict[str, str],
    sizes: tuple[int] = (2,),
):
    keyboard = InlineKeyboardBuilder()

    for text, data in btns.items():
        keyboard.add(InlineKeyboardButton(text=text, callback_data=data))

    return keyboard.adjust(*sizes).as_markup()


kb1 = get_callback_btns(
    btns={
        "За баги и стабильность": "q1_analyst",
        "За удобный интерфейс": "q1_product",
        "За сроки и план": "q1_project",
        "За привлечение клиентов": "q1_sales",
    },
    sizes=(2, 2),
)

kb2 = get_callback_btns(
    btns={
        "Разобрать таблицы": "q2_analyst",
        "Придумать новую фишку": "q2_product",
        "Расписать план на неделю": "q2_project",
        "Позвонить клиентам": "q2_sales",
    },
    sizes=(2, 2),
)

kb3 = get_callback_btns(
    btns={
        "Когда всё вылетает": "q3_analyst",
        "Кривой дизайн": "q3_product",
        '"Скучные задачи': "q3_project",
        "Навязчивая реклама": "q3_sales",
    },
    sizes=(2, 2),
)

kb4 = get_callback_btns(
    btns={
        "Лабораторная с закономерностями": "q4_analyst",
        "Проект с идеейс": "q4_product",
        "Команда и дедлайны": "q4_project",
        "Презентация и переговоры": "q4_sales",
    },
    sizes=(2, 2),
)

kb5 = get_callback_btns(
    btns={
        "Графики и экономия": "q5_analyst",
        "Похвала за новую функцию": "q5_product",
        "Проект сдан в срок": "q5_project",
        "Премия и сделка": "q5_sales",
    },
    sizes=(2, 2),
)

kb6 = get_callback_btns(
    btns={
        "Собираю данные и проверяю": "q6_analyst",
        "Ищу новый подход": "q6_product",
        "Разбиваю на шаги": "q6_project",
        "Обсуждаю с людьми": "q6_sales",
    },
    sizes=(2, 2),
)
