import asyncio
from aiogram import Bot, Dispatcher, types
import os

TOKEN = os.getenv("TOKEN")
YOUR_ID = 403907973  # твой ID

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def anon_msg(message: types.Message):
    text = message.text

    # Отправляем тебе сообщение
    await bot.send_message(YOUR_ID, f"💌 Анонимное сообщение:\n{text}")

    # Отвечаем отправителю
    await message.answer("✔️ Сообщение отправлено анонимно!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
