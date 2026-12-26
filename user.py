from aiogram import Bot, F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, ReplyKeyboardRemove

from config import config
import database as db
from keyboards import telefon_kb

router = Router()

class Royxat(StatesGroup):
    ism = State()
    telefon = State()

@router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    user = await db.get_user(message.from_user.id)
    if user:
        await message.answer(f"Assalomu alaykum, {user['name']}! Murojaatingizni yozing.")
        return
    await message.answer("Assalomu alaykum! Ro'yxatdan o'tish uchun ismingizni kiriting:")
    await state.set_state(Royxat.ism)

@router.message(Royxat.ism, F.text)
async def ism_olish(message: Message, state: FSMContext):
    await state.update_data(ism=message.text.strip())
    await message.answer("Telefon raqamingizni yuboring:", reply_markup=telefon_kb)
    await state.set_state(Royxat.telefon)

@router.message(Royxat.telefon, F.contact)
async def telefon_olish(message: Message, state: FSMContext):
    data = await state.get_data()
    phone = message.contact.phone_number
    await db.add_user(
        message.from_user.id,
        data["ism"],
        phone,
        message.from_user.username,
    )
    await state.clear()
    await message.answer(
        "Ro'yxatdan o'tdingiz! Endi murojaatingizni yozing.",
        reply_markup=ReplyKeyboardRemove(),
    )

@router.message(F.text)
async def murojaat_qabul(message: Message, bot: Bot):
    user = await db.get_user(message.from_user.id)
    if not user:
        await message.answer("Avval /start bosing va ro'yxatdan o'ting.")
        return
    appeal_id = await db.add_appeal(message.from_user.id, message.text)
    info = (
        f"Yangi murojaat (#{appeal_id[-6:]})\n"
        f"Ism: {user['name']}\n"
        f"Tel: {user['phone']}\n"
        f"ID: {message.from_user.id}\n"
        f"Matn: {message.text}"
    )
    for admin_id in config.admin_ids:
        try:
            await bot.send_message(admin_id, info)
        except Exception:
            pass
    await message.answer("Murojaatingiz qabul qilindi. Tez orada javob beramiz.")