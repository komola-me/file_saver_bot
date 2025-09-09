from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import File
from typing import List, Optional


async def save_file(
    session: AsyncSession,
    tg_file_id: str,
    file_name: str,
    file_type: str,
    file_size: int,
    user_id: int,
    category_id: int,
) -> File:
    new_file = File(
        tg_file_id=tg_file_id,
        file_name=file_name,
        file_type=file_type,
        file_size=file_size,
        user_id=user_id,
        category_id=category_id,
    )
    session.add(new_file)
    await session.commit()
    await session.refresh(new_file)
    return new_file


async def get_file(session: AsyncSession, file_id: int, user_id: int) -> Optional[File]:
    result = await session.execute(select(File).where(File.id == file_id).where(File.user_id == user_id))
    return result.scalar_one_or_none()


async def get_files_page(session: AsyncSession, category_id: int, user_id: int, page: int = 1, per_page: int = 5):
    offset = (page - 1) * per_page
    result = await session.execute(
        select(File)
        .where(File.category_id == category_id, File.user_id == user_id)
        .offset(offset)
        .limit(per_page)
    )
    files = result.scalars().all()

    total_result = await session.execute(
        select(File).where(File.category_id == category_id, File.user_id == user_id)
    )
    total = len(total_result.scalars().all())

    has_next = total > page * per_page
    return files, has_next
