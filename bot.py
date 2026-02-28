import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart

BOT_TOKEN = "8639989347:AAGzqW2ML6V6SOJlcQ55TeK2kej-Mn8L62Y"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "سلام 👋\n"
        "به ربات فروش nkyadak خوش آمدید 🛒\n\n"
        "به‌زودی می‌تونید قطعات خودرو رو ببینید و سفارش بدید 🚗"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
