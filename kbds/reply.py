from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

start_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="о боте"), KeyboardButton(text="про сам тест")],
    ],
    resize_keyboard=True,
)


del_kbd = ReplyKeyboardRemove()
