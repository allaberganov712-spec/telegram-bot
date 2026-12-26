from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from config import config
import database as db

router = Router()

def _is_admin(user_id: int) -> bool:
    return user_id in config.admin_ids

@router.message(Command("stats"))
async def stats(message: Message):
    if not _is_admin(message.from_user.id):
        return
    u_cnt, a_cnt = await db.get_stats()
    await message.answer(f"Foydalanuvchilar: {u_cnt}\nMurojaatlar: {a_cnt}")