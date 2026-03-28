import asyncio
import os
import logging
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

# from app.handlers.admin import admin_router
# from app.handlers.user import user_router

# Setting up logging
logging.basicConfig(level = logging.INFO)


async def main():
    # Loading variables from .env
    load_dotenv()
    bot_token = os.getenv('BOT_TOKEN')

    if not bot_token:
        raise ValueError("BOT_TOKEN not found in file")

    # Initializing the bot and dispatcher
    bot = Bot(token = bot_token)
    dp = Dispatcher()


    # dp.include_router(admin_router)
    # dp.include_router(user_router)

    logging.info("Бот успешно запущен!")

    # Remove webhooks and start polling
    await bot.delete_webhook(drop_pending_updates = True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Бот остановлен вручную.")