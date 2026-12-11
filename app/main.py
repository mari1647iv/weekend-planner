import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.config import settings

logging.basicConfig(level=logging.INFO)

dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "Привет! 👋\n\n"
        "Я твой персональный планировщик мероприятий.\n"
        f"Город по умолчанию: {settings.default_city}\n\n"
        "Скоро здесь появится возможность "
        "сохранять мероприятия и планировать досуг!"
    )

async def main():
    bot = Bot(token=settings.bot_token)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())