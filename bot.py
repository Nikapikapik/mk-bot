import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

BOT_TOKEN = "8647383203:AAHc0qdQIjZIXQfRiDMHzMElvAtY12Wu_9Y"
ADMIN_ID = 1459415641

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

class Anketa(StatesGroup):
    fio = State()
    specialty = State()
    phone = State()

@dp.message(CommandStart())
async def start(message: types.Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="📋 Заполнить анкету")]],
        resize_keyboard=True
    )
    await message.answer("Добро пожаловать в Частное Агентство Занятости МК!\nНажмите кнопку ниже:", reply_markup=kb)

@dp.message(F.text == "📋 Заполнить анкету")
async def start_anketa(message: types.Message, state: FSMContext):
    await state.set_state(Anketa.fio)
    await message.answer("Введите ваше ФИО:", reply_markup=ReplyKeyboardRemove())

@dp.message(Anketa.fio)
async def get_fio(message: types.Message, state: FSMContext):
    await state.update_data(fio=message.text)
    await state.set_state(Anketa.specialty)
    await message.answer("Введите вашу специальность:")

@dp.message(Anketa.specialty)
async def get_specialty(message: types.Message, state: FSMContext):
    await state.update_data(specialty=message.text)
    await state.set_state(Anketa.phone)
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="📱 Отправить номер", request_contact=True)]],
        resize_keyboard=True
    )
    await message.answer("Оставьте свой номер телефона. Мы с вами свяжемся!", reply_markup=kb)

@dp.message(Anketa.phone, F.contact)
async def get_phone(message: types.Message, state: FSMContext):
    phone = message.contact.phone_number
    data = await state.get_data()
    user = message.from_user
    await state.clear()

    await message.answer(
        "✅ Спасибо! Ваша анкета принята. Мы свяжемся с вами в ближайшее время.",
        reply_markup=ReplyKeyboardRemove()
    )

    await bot.send_message(
        ADMIN_ID,
        f"📬 Новая анкета!\n\n"
        f"👤 ФИО: {data['fio']}\n"
        f"🔧 Специальность: {data['specialty']}\n"
        f"📞 Телефон: {phone}\n"
        f"🆔 Telegram: @{user.username or 'нет username'}\n"
        f"📛 Имя в TG: {user.full_name}"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())