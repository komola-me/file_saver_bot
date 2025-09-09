from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from sqlalchemy.ext.asyncio import AsyncSession
from aiogram.utils.markdown import hbold

from app.services.user import get_or_create_user
from app.keyboards import main_menu_keyboard, back_to_menu_keyboard


router = Router()

@router.message(CommandStart())
async def command_start_handler(message: Message, session: AsyncSession):
    user = await get_or_create_user(session, message.from_user)

    welcome_text = (
        f"Hi, {hbold(user.first_name)}!\n"
        f"Welcome to File Saver bot!\n"
        f"Here you can upload and view your files!"
    )
    await message.answer(welcome_text, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == "menu_back")
async def menu_back_handler(callback: CallbackQuery):
    await callback.message.edit_text("Main Menu:", reply_markup=main_menu_keyboard())
    await callback.answer()