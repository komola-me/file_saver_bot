from aiogram import Router, types
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from aiogram.filters.callback_data import CallbackData

from app.keyboards import categories_keyboard,  files_keyboard, FileCallback
from app.services.file import get_files_page, get_file
from app.services.user import get_or_create_user
from app.models import Category, FileType

router = Router()

class CategoryCallback(CallbackData, prefix="cat"):
    id: int
    page: int = 1


class FilesPageCallback(CallbackData, prefix="page"):
    category_id: int
    page: int


@router.callback_query(lambda c: c.data == "my_files")
async def show_categories(callback: types.CallbackQuery, session: AsyncSession):
    user = await get_or_create_user(session, callback.from_user)
    result = await session.execute(
        select(Category).where(Category.user_id == user.id)
    )
    categories = result.scalars().all()

    if not categories:
        return await callback.message.answer("❌ You don’t have any categories yet.")

    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [
                types.InlineKeyboardButton(
                    text=cat.name,
                    callback_data=CategoryCallback(id=cat.id, page=1).pack()
                )
            ]
            for cat in categories
        ]
    )

    await callback.message.answer("📂 Choose a category:", reply_markup=keyboard)
    await callback.answer()


@router.callback_query(CategoryCallback.filter())
async def open_category(
    callback: types.CallbackQuery,
    callback_data: CategoryCallback,
    session: AsyncSession,
):
    user = await get_or_create_user(session, callback.from_user)
    files, has_next = await get_files_page(
        session, callback_data.id, user.id, page=callback_data.page
    )

    if not files:
        return await callback.message.answer("This category has no files yet.")

    await callback.message.answer(
        "📄 Files:",
        reply_markup=files_keyboard(callback_data.id, files, callback_data.page, has_next),
    )
    await callback.answer()


@router.callback_query(FilesPageCallback.filter())
async def paginate_files(
    callback: types.CallbackQuery,
    callback_data: FilesPageCallback,
    session: AsyncSession,
):
    user = await get_or_create_user(session, callback.from_user)
    files, has_next = await get_files_page(
        session, callback_data.category_id, user.id, page=callback_data.page
    )

    await callback.message.edit_reply_markup(
        reply_markup=files_keyboard(callback_data.category_id, files, callback_data.page, has_next)
    )
    await callback.answer()


@router.callback_query(FileCallback.filter())
async def send_file(
    callback: types.CallbackQuery,
    callback_data: FileCallback,
    session: AsyncSession,
):
    user = await get_or_create_user(session, callback.from_user)
    file = await get_file(session, callback_data.id, user.id)

    if not file:
        return await callback.answer("File not found.", show_alert=True)

    if file.file_type == FileType.DOCUMENT:
        await callback.message.answer_document(file.tg_file_id, caption=file.file_name or "")
    elif file.file_type == FileType.PHOTO:
        await callback.message.answer_photo(file.tg_file_id)
    elif file.file_type == FileType.VIDEO:
        await callback.message.answer_video(file.tg_file_id)
    elif file.file_type == FileType.AUDIO:
        await callback.message.answer_audio(file.tg_file_id)