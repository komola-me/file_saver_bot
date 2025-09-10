from aiogram.fsm.state import StatesGroup, State
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import Router, F
from aiogram.types import CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession

from app.keyboards import files_keyboard
from app.handlers.my_files import get_files_page
from app.handlers.menu import get_or_create_user
from app.models import File

router = Router()

class RenameStates(StatesGroup):
    waiting_for_new_name = State()


@router.callback_query(F.data.startswith("delete_file:"))
async def delete_file_handler(callback: CallbackQuery, session:AsyncSession):
    user = await get_or_create_user(session, callback.from_user)
    file_id = int(callback.data.split(":")[1])
    file = await session.get(File, file_id)

    category_id = file.category_id

    if not file:
        return await callback.answer("❌ File not found.", show_alert=True)

    await session.delete(file)
    await session.commit()

    await callback.message.edit_reply_markup(None)  # remove buttons
    await callback.message.answer(f"✅ File '{file.file_name}' deleted.")

    files, has_next = await get_files_page(session, category_id, user.id, page=1)

    if not files:
        await callback.message.edit_text("This category has no files yet.")
        return

    await callback.message.edit_text("📄 Files:", reply_markup=files_keyboard(category_id, files, page=1, has_next=has_next, category_name=""),)
    await callback.answer()