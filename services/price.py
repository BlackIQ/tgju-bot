# Libs
import httpx  # HTTPX

# Application
from core.settings import settings  # Core: Settings
from data.flags import flags  # Data: Flags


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


# Currency
async def get_currency_message() -> str:
    currencies = await get_prices("currency")

    messages: list[str] = []

    for currency in currencies:
        code = currency["key"].removeprefix("price_").upper()
        flag = flags.get(code, "🏳️")

        messages.append(
            f"{flag} {currency['title']}: {currency['price']}",
        )

    return "\n".join(messages)


# Gold
async def get_gold_message() -> str:
    golds = await get_prices("gold")

    messages: list[str] = []

    for index, gold_category in enumerate(golds):
        messages.append(gold_category["title"])

        for gold in gold_category["prices"]:
            messages.append(
                f"{gold['title']}: {gold['price']}",
            )

        if index < len(golds) - 1:
            messages.append("")

    return "\n".join(messages)
