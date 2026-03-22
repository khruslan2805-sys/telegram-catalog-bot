from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Словарь товаров для каждой категории
products_data = {
    "electronics": [
        {"name": "Смартфон", "price": "500$", "id": "prod_phone"},
        {"name": "Ноутбук", "price": "1000$", "id": "prod_laptop"}
    ],
    "clothes": [
        {"name": "Футболка", "price": "20$", "id": "prod_tshirt"},
        {"name": "Джинсы", "price": "40$", "id": "prod_jeans"}
    ],
    "food": [
        {"name": "Бургер", "price": "5$", "id": "prod_burger"},
        {"name": "Пицца", "price": "10$", "id": "prod_pizza"}
    ]
}

def get_products_keyboard(category_key):
    keyboard = []
    for product in products_data.get(category_key, []):
        keyboard.append([InlineKeyboardButton(text=f"{product['name']} — {product['price']}", callback_data=product['id'])])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
