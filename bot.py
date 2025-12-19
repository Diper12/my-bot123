import asyncio
import wikipediaapi
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart

TOKEN = "8401100663:AAFCVUkN33R2H76aX7jVMpqNAFUeBV8vVT4"

bot = Bot(token=TOKEN)
dp = Dispatcher()

wiki = wikipediaapi.Wikipedia(
    language="ru",
    user_agent="WikiBot/1.0"
)

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "📚 Я Википедия-бот\n\n"
        "Напиши тему — я найду статью."
    )

@dp.message()
async def search(message: Message):
    page = wiki.page(message.text)

    if not page.exists():
        await message.answer("❌ Статья не найдена")
        return

    await message.answer(
        f"📖 {page.title}\n\n"
        f"{page.summary[:700]}..."
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
