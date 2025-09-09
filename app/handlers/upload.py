from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.user import get_or_create_user
from app.services.category import get_or_create_category
from app.services.file import save_file
from app.models import FileType

router = Router()

class UploadStates(StatesGroup):
    waiting_for_category = State()
    waiting_for_file = State()


@router.callback_query(F.data == "upload_file")
async def ask_category(callback: CallbackQuery, state: FSMContext):
    await state.set_state(UploadStates.waiting_for_category)
    await callback.message.answer("📂 Send me the category name for the file you want to save:")


@router.message(UploadStates.waiting_for_category)
async def receive_category(message: Message, state: FSMContext):
    await state.update_data(category_name=message.text)
    await state.set_state(UploadStates.waiting_for_file)
    await message.answer("📄 Now send me the file you want to save:")


@router.message(UploadStates.waiting_for_file, F.document | F.photo | F.video | F.audio)
async def receive_file(message: Message, state: FSMContext, session: AsyncSession):
    user = await get_or_create_user(session, message.from_user)

    data = await state.get_data()

    category = await get_or_create_category(session, data["category_name"], user.id)

    file_id = None
    file_name = None
    file_size = None
    file_type = None

    if message.document:
        doc = message.document
        file_id = doc.file_id
        file_name = doc.file_name
        file_size = doc.file_size
        file_type = FileType.DOCUMENT

    elif message.photo:
        photo = message.photo[-1]  # best resolution
        file_id = photo.file_id
        file_type = FileType.PHOTO

    elif message.video:
        vid = message.video
        file_id = vid.file_id
        file_name = vid.file_name
        file_size = vid.file_size
        file_type = FileType.VIDEO

    elif message.audio:
        aud = message.audio
        file_id = aud.file_id
        file_name = aud.file_name
        file_size = aud.file_size
        file_type = FileType.AUDIO

    else:
        return await message.answer("❌ Please send document, photo, video, or audio only!")

    # save to DB
    await save_file(
        session,
        tg_file_id=file_id,
        file_name=file_name,
        file_type=file_type,
        file_size=file_size,
        user_id=user.id,
        category_id=category.id,
    )

    await message.answer(f"✅ File saved in category: {category.name}")
    await state.clear()


@router.message(UploadStates.waiting_for_file, F.document)
async def receive_file(message: Message, state: FSMContext, session: AsyncSession):
    user = await get_or_create_user(session, message.from_user)

    data = await state.get_data()

    category = await get_or_create_category(session, data["category_name"], user.id)

    await save_file(
        session,
        tg_file_id=message.document.file_id,
        file_name=message.document.file_name,
        file_type=FileType.DOCUMENT,
        file_size=message.document.file_size,
        user_id=user.id,
        category_id=category.id,
    )
    await message.answer(f"✅ File saved in category: {category.name}")
    await state.clear()