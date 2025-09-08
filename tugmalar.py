# tugmalar.py
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Asosiy menyu
menyu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text='📱 Ijtimoiy tarmoqlar', callback_data='social')
    ]
])

# Ijtimoiy tarmoqlar menyusi
ijtimoiy_tarmoqlar = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text='Instagram', url='https://instagram.com/allamov_009'),
        InlineKeyboardButton(text='YouTube', url='https://youtube.com/@yourchannel')
    ],
    [
        InlineKeyboardButton(text='🔙 Orqaga', callback_data='back_to_menu')
    ]
])
