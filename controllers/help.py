# Libs
from aiogram.types import Message  # AioGram Types


async def help_handler(message: Message) -> None:
    res_message = "\n".join([
        "گویا به کمک احتیاج داری! الان راهنماییت میکنم.",
        "",
        "/start - ربات رو از اول میکنه",
        "/help - میای همینجا",
        "/about - درباره ربات میخونی چی هست",
        "/currency - بخش قیمت ارزها",
        "/gold - بخش طلایی قیمت طلاها",
        "",
        "بازم اگر سوالی داشتی یا مشکلات حل نشد راه داریم!",
        "به خودم ایمیل بزن: hi@amirhossein.info سریع جواب میدم.",
    ])

    await message.answer(res_message)
