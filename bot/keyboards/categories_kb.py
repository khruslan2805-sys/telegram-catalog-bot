from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

categories_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="📱 Электроника", callback_data="category_electronics")],
        [InlineKeyboardButton(text="👗 Одежда", callback_data="category_clothes")],
        [InlineKeyboardButton(text="🍔 Еда", callback_data="category_food")],
    ]
)
