# Libs
import httpx  # HTTPX
from aiogram.types import (
    Message,
)  # AioGram Types

# Application
from core.settings import settings  # Core: Settings
from data.flags import flags  # Data: Flags


def attach_flag(value: str) -> str:
    code = value.removeprefix("price_").upper()

    return flags.get(code, "🏳️")


# Currency
async def currency_handler(message: Message) -> None:
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            response = await client.get(
                f"{settings.base_url}/api/price/currency",
                headers={
                    "X-Client-ID": "TGJU_BOT",
                },
            )
            response.raise_for_status()

        except httpx.HTTPError:
            return await message.answer("متأسفانه نتونستم قیمت ارزها رو دریافت کنم...")

    currencies = response.json()

    print(currencies)

    messages: list[str] = []

    for currency in currencies:
        messages.append(
            f"{attach_flag(currency['key'])} "
            f"{currency['title']}: {currency['price']}",
        )

    res_message = "\n".join(messages)

    await message.answer(res_message)
