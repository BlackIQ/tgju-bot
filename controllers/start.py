# Libs
from aiogram.types import Message  # AioGram Types


# Start
async def command_start_handler(message: Message) -> None:
    res_message = "\n".join([
        "🚀 به ربات قیمت لحظه ای خوش اومدی!",
        "",
        "با این ربات میتونی هر لحظه ای که بخوای قیمت طلا و دلار رو دریافت کنی!",
        "",
        "برای شروع، یکی از گزینه‌های زیر رو انتخاب کن 👇",
    ])

    await message.answer(res_message)
