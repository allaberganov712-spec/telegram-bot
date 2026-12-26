from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

telefon_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="Telefon raqamni yuborish", request_contact=True)]],
    resize_keyboard=True,
    one_time_keyboard=True,
)