from aiogram.fsm.state import State, StatesGroup

class CarSelection(StatesGroup):
    choose_type = State()
    choose_brand = State()
    choose_model = State()
    search_manual = State()
    send_photo = State()