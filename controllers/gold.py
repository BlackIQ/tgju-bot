# Libs
import httpx  # HTTPX
from aiogram.types import (
    Message,
)  # AioGram Types

# Application
from core.settings import settings  # Core: Settings


# Gold
async def gold_handler(message: Message) -> None:
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            response = await client.get(
                f"{settings.base_url}/api/price/gold",
                headers={
                    "X-Client-ID": "TGJU_BOT",
                },
            )
            response.raise_for_status()

        except httpx.HTTPError:
            return await message.answer("متأسفانه نتونستم قیمت طلا رو دریافت کنم...")

    golds = response.json()

    print(golds)

    messages: list[str] = []

    for index, gold_category in enumerate(golds):
        messages.append(gold_category["title"])

        for gold in gold_category["prices"]:
            messages.append(
                f"{gold['title']}: {gold['price']}",
            )

        if index < len(golds) - 1:
            messages.append("")

    res_message = "\n".join(messages)

    await message.answer(res_message)
