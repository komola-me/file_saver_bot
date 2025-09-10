from aiogram.filters.callback_data import CallbackData
from aiogram.fsm.context import FSMContext

class CategoryCallback(CallbackData, prefix="cat"):
    id: int
    page: int = 1


class FilesPageCallback(CallbackData, prefix="page"):
    category_id: int
    page: int


class FileCallback(CallbackData, prefix="file"):
    id: int