from aiogram.fsm.state import StatesGroup, State

class CatalogState(StatesGroup):
    category = State()
    product = State()
    name = State()
    phone = State()
    