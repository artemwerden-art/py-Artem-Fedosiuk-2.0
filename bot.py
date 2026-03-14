import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from state import CarSelection
from config import TOKEN
from state import CarSelection
from models import cars, auto_types, brands_by_type, models_by_type_and_brand, price_by_model
from keyboards import create_keyboard
from models import show_data
from aiogram import F

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("bot_logger.log", mode="a", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message, state: FSMContext):
    await message.answer(
        "Виберіть тип авто або шукайте вручну:",
        reply_markup=create_keyboard(auto_types, add_search=True)
    )
    await state.set_state(CarSelection.choose_type)

@dp.message(CarSelection.choose_type)
async def choose_type(message: Message, state: FSMContext):
    type_name = message.text
    if type_name == "🔍 Пошук":
        await message.answer("Введіть тип авто вручну:")
        await state.set_state(CarSelection.search_manual)
        return
    if type_name not in auto_types:
        await message.answer("Будь ласка, оберіть зі списку.")
        return
    await state.update_data(type=type_name)
    await message.answer(
        "Оберіть бренд:",
        reply_markup=create_keyboard(brands_by_type(type_name), add_back=True)
    )
    await state.set_state(CarSelection.choose_brand)

@dp.message(CarSelection.choose_brand)
async def choose_brand(message: Message, state: FSMContext):
    brand_name = message.text
    data = await state.get_data()
    type_name = data.get("type")
    if brand_name == "🔙 Повернутися":
        await message.answer(
            "Оберіть тип авто:",
            reply_markup=create_keyboard(auto_types, add_search=True)
        )
        await state.set_state(CarSelection.choose_type)
        return
    if brand_name not in brands_by_type(type_name):
        await message.answer("Будь ласка, оберіть зі списку.")
        return
    await state.update_data(brand=brand_name)
    await message.answer(
        "Оберіть модель:",
        reply_markup=create_keyboard(models_by_type_and_brand(type_name, brand_name), add_back=True, add_search=True)
    )
    await state.set_state(CarSelection.choose_model)

@dp.message(CarSelection.choose_model)
async def choose_model(message: Message, state: FSMContext):
    model_name = message.text
    data = await state.get_data()
    type_name = data.get("type")
    brand_name = data.get("brand")

    if "Повернутися" in model_name:
        await message.answer(
            "Оберіть бренд:",
            reply_markup=create_keyboard(brands_by_type(type_name), add_back=True)
        )
        await state.set_state(CarSelection.choose_brand)
        return

    if "Пошук" in model_name:
        await message.answer("Введіть назву авто вручну:")
        await state.set_state(CarSelection.search_manual)
        return

    if model_name not in models_by_type_and_brand(type_name, brand_name):
        await message.answer("Будь ласка, оберіть зі списку.")
        return

    price = price_by_model(type_name, brand_name, model_name)
    await message.answer(f"Ви обрали {type_name} {brand_name} {model_name}. Ціна: ${price}")
    await state.clear()

@dp.message(CarSelection.search_manual)
async def search_manual(message: Message, state: FSMContext):
    query = message.text.lower()
    results = [car for car in cars if query in f"{car.brand} {car.model}".lower()]
    if not results:
        await message.answer("Авто не знайдено. Спробуйте ще раз або поверніться назад.")
        return
    for car in results:
        await message.answer(f"{car.type} {car.brand} {car.model} — Ціна: ${car.price}") 
    await state.clear()

@dp.message(CarSelection.send_photo, F.photo)
async def save_car_photo(message: Message, state: FSMContext):
    photo_id = message.photo[-1].file_id
    await state.update_data(photo_id=photo_id)

    data = await state.get_data()

    reply_text = (
        "<b>Ваш вибір авто:</b>\n\n"
        f"🚗 Тип: {data.get('type')}\n"
        f"🏷 Бренд: {data.get('brand')}\n"
        f"📌 Модель: {data.get('model')}"
    )

    await message.answer_photo(
        photo=data["photo_id"],
        caption=reply_text,
        parse_mode="HTML"
    )

    await state.clear()

@dp.message(lambda message: "Повернутися" in message.text)
async def back_to_start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Виберіть тип авто:",
        reply_markup=create_keyboard(auto_types, add_search=True)
    )
    await state.set_state(CarSelection.choose_type)

async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())