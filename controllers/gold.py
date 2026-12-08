# Libs
import httpx  # HTTPX
from aiogram.types import (
    Message,
)  # AioGram Types

# Application
from services.price import get_gold_message  # Services: Price


# Gold
async def gold_handler(message: Message) -> None:
    try:
        res_message = await get_gold_message()

    except httpx.HTTPError:
        return await message.answer(
            "متأسفانه نتونستم قیمت طلا رو دریافت کنم...",
        )

    await message.answer(res_message)
