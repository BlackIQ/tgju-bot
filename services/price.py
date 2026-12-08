# Libs
from zoneinfo import ZoneInfo

import httpx  # HTTPX
from aiogram import md  # AioGram
from persiantools.jdatetime import JalaliDateTime  # Persian Tools

# Application
from core.settings import settings  # Core: Settings

# Constants
TIMEZONE = ZoneInfo("Asia/Tehran")
MAX_MESSAGE_LENGTH = 3900


# Prices
async def get_prices(endpoint: str) -> list:
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(
            f"{settings.base_url}/api/price/{endpoint}",
            headers={
                "X-Client-ID": "TGJU_BOT",
            },
        )
        response.raise_for_status()

    return response.json()


# Formatting
def format_timestamp() -> str:
    timestamp = JalaliDateTime.now()

    return timestamp.strftime("%Y/%m/%d - %H:%M")


def format_footer() -> str:
    timestamp = format_timestamp()

    footer_messages = [
        "",
        "",
        md.italic(f"آپدیت: {timestamp} 🕒"),
    ]

    return "\n".join(footer_messages)


# Currency
async def get_currency_message() -> str:
    currencies = await get_prices("currency")

    messages: list[str] = [
        f"{md.bold('💵 قیمت ارز جهانی')}",
        "",
    ]

    for currency in currencies:
        # code = currency["key"].removeprefix("price_").upper()
        # flag = flags.get(code, "🏳️")

        title = currency["title"]
        price = currency["price"]

        messages.append(
            f"{md.bold(title)}: {price}",
            # f"{md.bold(title)} {flag}: {price}",
        )

    return "\n".join(messages) + format_footer()


# Gold
async def get_gold_message() -> str:
    golds = await get_prices("gold")

    messages: list[str] = [
        f"{md.bold('🥇 قیمت طلا')}",
        "",
    ]

    for index, gold_category in enumerate(golds):
        category = gold_category["title"]

        messages.append(md.bold(category))

        for gold in gold_category["prices"]:
            title = gold["title"]
            price = gold["price"]

            messages.append(
                f"{md.bold(title)}: {price}",
            )

        if index < len(golds) - 1:
            messages.append("")

    return "\n".join(messages) + format_footer()
