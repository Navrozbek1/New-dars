from telebot import types

def obuna_tugmalar(channels):
    tugma = types.InlineKeyboardMarkup(row_width=1)
    for channel in channels:
        tugma.add(types.InlineKeyboardButton(f"➕ {channel}", url=f"https://t.me/{channel.lstrip('@')}"))
    tugma.add(types.InlineKeyboardButton("✅ Obunani tekshirish", callback_data="check_subs"))
    return tugma








# # tugmalar.py
# from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
#
# # Asosiy menyu
# menyu = InlineKeyboardMarkup(inline_keyboard=[
#     [
#         InlineKeyboardButton(text='📱 Ijtimoiy tarmoqlar', callback_data='social')
#     ]
# ])
#
# # Ijtimoiy tarmoqlar menyusi
# ijtimoiy_tarmoqlar = InlineKeyboardMarkup(inline_keyboard=[
#     [
#         InlineKeyboardButton(text='Instagram', url='https://instagram.com/allamov_009'),
#         InlineKeyboardButton(text='YouTube', url='https://youtube.com/@yourchannel')
#     ],
#     [
#         InlineKeyboardButton(text='🔙 Orqaga', callback_data='back_to_menu')
#     ]
# ])
