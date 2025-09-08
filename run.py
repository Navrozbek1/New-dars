# run.py
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from config import TOKEN
from tugmalar import menyu, ijtimoiy_tarmoqlar

# Bot va Dispatcher
bot = Bot(token=TOKEN)
dp = Dispatcher()

# /start komandasi
@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "👋 Salom!\nQuyidagilardan birini tanlang:",
        reply_markup=menyu
    )

# Ijtimoiy tarmoqlar tugmasi bosilganda
@dp.callback_query(F.data == "social")
async def social_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        "Bizning ijtimoiy tarmoqlarimiz 👇",
        reply_markup=ijtimoiy_tarmoqlar
    )

# Orqaga tugmasi bosilganda
@dp.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery):
    await callback.message.edit_text(
        "👋 Salom!\nQuyidagilardan birini tanlang:",
        reply_markup=menyu
    )

# Botni ishga tushirish
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())


# import asyncio
# from aiogram import Bot, Dispatcher
# from aiogram.types import Message
# from aiogram.filters import CommandStart
#
# from tugmalar import *        # Tugmalarni olib kelyapmiz
# from config import TOKEN      # Tokenni config fayldan olayapmiz
#
# # Bot va Dispatcher yaratamiz
# bot = Bot(token=TOKEN)
# dp = Dispatcher()
#
# # /start komandasi
# @dp.message(CommandStart())
# async def start_handler(message: Message):
#     await message.answer(
#         "👋 Salom, hurmatli foydalanuvchi!\n\nQuyidagi tugmalar orqali bizning ijtimoiy tarmoqlarimizga o'tishingiz mumkin.",
#         reply_markup=menyu
#     )
#
# # Botni ishga tushuruvchi asosiy funksiya
# async def main():
#     await dp.start_polling(bot)
#
# if __name__ == "__main__":
#     asyncio.run(main())


# import asyncio
# from aiogram import Bot, Dispatcher
# from aiogram.types import Message
# from aiogram.filters import CommandStart
# from tugmalar import *
# from config import TOKEN
#
# # Bot va Dispatcher yaratamiz
# bot = Bot(token=TOKEN)
# dp = Dispatcher()
#
# # /start komandasi uchun funksiya
# @dp.message(CommandStart())
# async def start_handler(message: Message):
#     await message.answer("Salom! Men oddiy Telegram botman 😊\nFoydali menyu !",reply_markup=menyu)
#
# # Botni ishga tushuradigan funksiya
# async def main():
#     await dp.start_polling(bot)
#
# # Dastur boshlanishi
# if __name__ == "__main__":
#     asyncio.run(main())
