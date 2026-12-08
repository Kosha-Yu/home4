import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand

from config import BOT_TOKEN
from handlers import router


async def main() -> None:
    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    await bot.set_my_commands([
        BotCommand(command="start", description="Приветствие"),
        BotCommand(command="quiz", description="Начать викторину"),
        BotCommand(command="help", description="Список команд"),
    ])

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
