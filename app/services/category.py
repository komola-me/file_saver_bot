from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Category

async def get_categories(session: AsyncSession, user_id: int):
    result = await session.execute(select(Category).where(Category.user_id == user_id))

    return result.scalars().all()


async def get_or_create_category(session: AsyncSession, category_name: str, user_id: int):
    result = await session.execute(
        select(Category).where(Category.user_id == user_id, Category.name == category_name)
    )

    category = result.scalar_one_or_none()
    if not category:
        category = Category(name=category_name, user_id=user_id)
        session.add(category)

        await session.commit()
        await session.refresh(category)

    return category