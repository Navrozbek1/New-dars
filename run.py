import telebot
from config import TOKEN, CHANNELS
from tugmalar import obuna_tugmalar

bot = telebot.TeleBot(TOKEN)

# 👀 Qaysi kanallarga hali obuna emas — shuni aniqlaydi
def get_unsubscribed_channels(user_id):
    not_joined = []
    for channel in CHANNELS:
        try:
            member = bot.get_chat_member(channel, user_id)
            if member.status not in ['member', 'administrator', 'creator']:
                not_joined.append(channel)
        except Exception as e:
            print(f"Xatolik: {e}")
            not_joined.append(channel)
    return not_joined

# /start komandasi
@bot.message_handler(commands=['start'])
def start_message(message):
    user_id = message.from_user.id
    not_joined = get_unsubscribed_channels(user_id)

    if not not_joined:
        bot.send_message(message.chat.id, "👋 Salom! Botdan bemalol foydalanishingiz mumkin.")
    else:
        bot.send_message(message.chat.id, "Iltimos, quyidagi kanallarga obuna bo‘ling 👇", reply_markup=obuna_tugmalar(not_joined))

# ✅ "Obunani tekshirish" bosilganda
@bot.callback_query_handler(func=lambda call: call.data == "check_subs")
def callback_check(call):
    user_id = call.from_user.id
    not_joined = get_unsubscribed_channels(user_id)

    if not not_joined:
        bot.answer_callback_query(call.id, "✅ Obuna tasdiqlandi!")
        bot.send_message(call.message.chat.id, "👋 Salom! Botdan bemalol foydalanishingiz mumkin.")
    else:
        bot.answer_callback_query(call.id, "❌ Obuna topilmadi.")
        bot.send_message(call.message.chat.id, "Iltimos, quyidagi kanallarga obuna bo‘ling 👇", reply_markup=obuna_tugmalar(not_joined))

# 🔁 Botni ishga tushirish
bot.polling()




""" Bot tasnifi Bu bot 80% IA yordamida yaratilgan ! """
