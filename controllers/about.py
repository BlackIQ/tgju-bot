# Libs
from aiogram import md  # AioGram
from aiogram.types import Message  # AioGram Types


async def about_handler(message: Message) -> None:
    res_message = "\n".join([
        "این بات یک پروژه اوپن سورس میباشد که راحت بتونید قیمت های لحظه رو مشاهده "
        "کنید!",
        "",
        "منبع اطلاعاتی این بات، سرویس اسکرپر TGJU میباشد که توسط سازنده همین بات "
        "ساخته شده است.",
        f"Source: {md.link('TGJU Scrapper', 'https://tgju.amirhossein.info/redoc')}",
        "",
        f"Made with ❤️ by {md.link('Amirhossein', 'https://amirhossein.info')}",
    ])

    await message.answer(res_message)
