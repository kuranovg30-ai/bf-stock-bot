import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Привет! Я твой личный бот для отслеживания стока в Blox Fruits от Tayzi.")

@dp.message(Command("stock"))
async def cmd_stock(message: Message):
    await message.answer("Скоро здесь появится актуальный сток фруктов!")

async def main():
    print("Бот запущен и слушает сообщения...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
