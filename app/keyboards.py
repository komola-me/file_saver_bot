from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters.callback_data import CallbackData

class FileCallback(CallbackData, prefix="file"):
    id: int

def main_menu_keyboard() -> InlineKeyboardBuilder:
    builder = InlineKeyboardBuilder()
    builder.button(text="Upload File", callback_data="upload_file")
    builder.button(text="My Files",     callback_data="my_files")
    builder.adjust(1)

    return builder.as_markup()


def back_to_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[InlineKeyboardButton(text="Back To Menu", callback_data="menu_back")]
    )


def categories_keyboard(categories: list):
    kb = InlineKeyboardBuilder()
    for cat in categories:
        kb.button(text=cat.name, callback_data=f"cat_{cat.id}")
    return kb.as_markup()


def files_keyboard(category_id: int, files: list, page: int, has_next: bool):
    builder = InlineKeyboardBuilder()

    for file in files:
        builder.button(
            text=file.file_name,
            callback_data=FileCallback(id=file.id).pack(),  # ✅ correct
        )

    if page > 1:
        builder.button(
            text="⬅ Prev",
            callback_data=f"files_page:{category_id}:{page-1}"
        )
    if has_next:
        builder.button(
            text="Next ➡",
            callback_data=f"files_page:{category_id}:{page+1}"
        )

    builder.adjust(1)
    return builder.as_markup()
