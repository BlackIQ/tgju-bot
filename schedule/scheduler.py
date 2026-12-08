# Libs
import logging  # Logging

import httpx  # HTTPX
from aiogram import Bot  # AioGram
from apscheduler.schedulers.asyncio import AsyncIOScheduler  # Scheduler

# Application
from services.price import (
    get_currency_message,
    get_gold_message,
)  # Services: Prices

logger = logging.getLogger(__name__)

scheduler = AsyncIOScheduler()


async def publish_currency(bot: Bot) -> None:
    try:
        message = await get_currency_message()

        await bot.send_message(
            chat_id="@iranian_price",
            text=message,
        )

    except httpx.HTTPError:
        logger.exception("Failed to publish currency prices.")


async def publish_gold(bot: Bot) -> None:
    try:
        message = await get_gold_message()

        await bot.send_message(
            chat_id="@iranian_price",
            text=message,
        )

    except httpx.HTTPError:
        logger.exception("Failed to publish gold prices.")


# Publish
async def publish_post(bot: Bot) -> None:
    await publish_currency(bot)
    await publish_gold(bot)


def setup_scheduler(bot: Bot) -> None:
    scheduler.add_job(
        publish_post,
        trigger="cron",
        minute="*/15",
        second=0,
        kwargs={"bot": bot},
        id="publish_post",
        replace_existing=True,
    )

    scheduler.start()
