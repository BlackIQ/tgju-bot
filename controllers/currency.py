# Libs
import httpx  # HTTPX
from aiogram.types import (
    Message,
)  # AioGram Types

# Application
from services.price import get_currency_message  # Services: Price


# Currency
async def currency_handler(message: Message) -> None:
    try:
        res_message = await get_currency_message()

    except httpx.HTTPError:
        return await message.answer(
            "متأسفانه نتونستم قیمت ارزها رو دریافت کنم...",
        )

    await message.answer(res_message)
