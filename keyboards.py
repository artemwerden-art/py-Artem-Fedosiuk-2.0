from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

def create_keyboard(items: list[str], row_width: int = 2, add_back: bool = False, add_search: bool = False):
    builder = ReplyKeyboardBuilder()
    
    for item in items:
        builder.add(KeyboardButton(text=item))
    
    if add_back:
        builder.add(KeyboardButton(text="⬅️ Повернутися"))
    
    if add_search:
        builder.add(KeyboardButton(text="🔍 Пошук"))
    
    builder.adjust(row_width)
    return builder.as_markup(resize_keyboard=True)