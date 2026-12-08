# Libs
import asyncio  # AsyncIO
import logging  # Logging
import sys  # System

from aiogram import Bot, Dispatcher  # AioGram
from aiogram.client.default import DefaultBotProperties  # AioGram Client
from aiogram.enums import ParseMode  # AioGram Enums
from aiogram.filters import CommandStart, Command  # AioGram Filters

# Application
from controllers import (
    start,
    about,
    help,
    currency,
    gold,
)  # Controllers
from core.settings import settings  # Core: Settings
from schedule.scheduler import setup_scheduler  # Schedule: Scheduler


async def main() -> None:
    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(
            parse_mode=ParseMode.MARKDOWN,
        ),
    )

    dp = Dispatcher()

    dp.message.register(start.command_start_handler, CommandStart())
    dp.message.register(about.about_handler, Command("about"))
    dp.message.register(help.help_handler, Command("help"))

    dp.message.register(currency.currency_handler, Command("currency"))
    dp.message.register(gold.gold_handler, Command("gold"))

    setup_scheduler(bot)

    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)

    asyncio.run(main())
