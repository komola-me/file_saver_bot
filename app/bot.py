import sys
import logging
import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from decouple import config

from app.database import AsyncSessionLocal
from app.middlewares import DbSessionMiddleware
from app.handlers.menu import router as main_router
from app.handlers.upload import router as upload_router
from app.handlers.my_files import router as my_files_router
from app.handlers.update import router as update_router


logging.basicConfig(level=logging.INFO, stream=sys.stdout)
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

BOT_TOKEN = config('BOT_TOKEN')

def create_bot() -> Bot:
    return Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )


def create_dispatcher() -> Dispatcher:
    dp = Dispatcher()
    dp.update.middleware(DbSessionMiddleware(session_factory=AsyncSessionLocal))
    dp.include_router(main_router)
    dp.include_router(upload_router)
    dp.include_router(my_files_router)
    dp.include_router(update_router)

    return dp


async def main() -> None:
    bot = create_bot()
    dispatcher = create_dispatcher()

    await dispatcher.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
