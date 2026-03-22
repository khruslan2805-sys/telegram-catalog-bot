from aiogram import Router, F
from aiogram.types import CallbackQuery, Message, Contact, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from bot.states.catalog_state import CatalogState
from bot.keyboards.products_kb import get_products_keyboard, products_data
from bot.keyboards.categories_kb import categories_keyboard
from bot.config import ADMIN_ID

router = Router()

# 1️⃣ Выбор категории
@router.callback_query(F.data.startswith("category"))
async def choose_category(callback: CallbackQuery, state: FSMContext):
    category_key = callback.data.split("_")[1]
    await state.update_data(category=category_key)
    await state.set_state(CatalogState.product)
    await callback.message.answer(
        "Выберите товар:",
        reply_markup=get_products_keyboard(category_key)
    )
    await callback.answer()

# 2️⃣ Выбор товара
@router.callback_query(F.data.startswith("prod"))
async def choose_product(callback: CallbackQuery, state: FSMContext):
    product_id = callback.data
    category_key = (await state.get_data())['category']
    product_name = next((p['name'] for p in products_data[category_key] if p['id']==product_id), product_id)
    await state.update_data(product=product_name)
    await state.set_state(CatalogState.name)
    await callback.message.answer("Введите ваше имя:")

# 3️⃣ Ввод имени
@router.message(CatalogState.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(CatalogState.phone)
    await message.answer(
        "Введите ваш телефон или нажмите кнопку ниже:",
        reply_markup=ReplyKeyboardRemove()
    )

# 4️⃣ Ввод телефона
@router.message(CatalogState.phone, F.contact)
async def get_phone_contact(message: Message, state: FSMContext):
    phone = message.contact.phone_number
    await process_order(state, message, phone)

@router.message(CatalogState.phone)
async def get_phone_text(message: Message, state: FSMContext):
    phone = message.text
    await process_order(state, message, phone)

# Общая функция обработки
async def process_order(state: FSMContext, message: Message, phone: str):
    await state.update_data(phone=phone)
    data = await state.get_data()

    text_admin = (
        "🛒 Новая заявка из каталога\n\n"
        f"Категория: {data['category']}\n"
        f"Товар: {data['product']}\n"
        f"Имя: {data['name']}\n"
        f"Телефон: {data['phone']}"
    )

    await message.bot.send_message(ADMIN_ID, text_admin)
    await message.answer("✅ Ваша заявка отправлена!")
    await state.clear()
    