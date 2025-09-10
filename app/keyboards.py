from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters.callback_data import CallbackData

from app.handlers.callbacks import CategoryCallback, FileCallback, FilesPageCallback

def main_menu_keyboard() -> InlineKeyboardBuilder:
    builder = InlineKeyboardBuilder()
    builder.button(text="Upload File", callback_data="upload_file")
    builder.button(text="My Files",     callback_data="my_files")
    builder.adjust(1)

    return builder.as_markup()


def back_to_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="Back To Menu", callback_data="menu_back")]]
    )


def categories_keyboard(categories: list):
    kb = InlineKeyboardBuilder()
    for cat in categories:
        kb.button(text=cat.name, callback_data=f"cat_{cat.id}")
    return kb.as_markup()


def files_keyboard(category_id: int, files: list, page: int, has_next: bool, category_name: str):
    builder = InlineKeyboardBuilder()

    for file in files:
        # File name button (full row)
        builder.row(
            InlineKeyboardButton(
                text=file.file_name,
                callback_data=FileCallback(id=file.id).pack()
            )
        )

        # Delete and Rename buttons in the same row
        builder.row(
            InlineKeyboardButton(
                text="🗑 Delete",
                callback_data=f"delete_file:{file.id}"
            ),
            InlineKeyboardButton(
                text="✏ Rename",
                callback_data=f"rename_file:{file.id}"
            )
        )

    # Pagination buttons
    pagination_buttons = []
    if page > 1:
        pagination_buttons.append(
            InlineKeyboardButton(
                text="⬅ Prev",
                callback_data=FilesPageCallback(category_id=category_id, page=page-1).pack()
            )
        )
    if has_next:
        pagination_buttons.append(
            InlineKeyboardButton(
                text="Next ➡",
                callback_data=FilesPageCallback(category_id=category_id, page=page+1).pack()
            )
        )
    if pagination_buttons:
        builder.row(*pagination_buttons)

    # Add File button
    builder.row(
        InlineKeyboardButton(
            text="➕ Add File",
            callback_data=FilesPageCallback(category_id=category_id, page=page+1).pack()
        )
    )

    return builder.as_markup()
