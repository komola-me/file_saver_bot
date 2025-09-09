from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models import User
# from sqlalchemy.orm import selectinload

async def get_or_create_user(session: AsyncSession, telegram_user) -> User:
    result = await session.execute(select(User).where(User.telegram_id == telegram_user.id))

    user = result.scalar_one_or_none()

    if user is None:
        user = User(
            telegram_id = telegram_user.id,
            username = telegram_user.username,
            first_name = telegram_user.first_name,
            last_name = telegram_user.last_name,
        )
        session.add(user)

        await session.commit()
        await session.refresh(user)

        result = await session.execute(
            select(User).where(User.telegram_id == telegram_user.id)
            )

        user = result.scalar_one_or_none()

    return user