import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from aiogram.filters import Command

TOKEN = "8206280427:AAHa5jdHtkqJ_r5rhIxKfLhxIxgjYFXcAW8"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_command(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Отлично", callback_data="good")],
            [InlineKeyboardButton(text="Плохо", callback_data="bad")]
        ]
    )
    await message.answer("Здравствуйте, как дела?", reply_markup=keyboard)

@dp.callback_query()
async def handle_button(callback: CallbackQuery):
    if callback.data == "good":
        await callback.message.answer("Молодец 👍")
    elif callback.data == "bad":
        await callback.message.answer("Не расстраивайся 😌")
    await callback.answer()  # закрывает "часики" на кнопке

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
