from html import escape

import telebot
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

import database
from ai import ai_javob
from data import MAVZULAR, qidir


def menyu():
    tugmalar = InlineKeyboardMarkup(row_width=3)
    tugmalar.add(*[InlineKeyboardButton(m["nomi"], callback_data=kalit)
                   for kalit, m in MAVZULAR.items()])
    return tugmalar


def matn(m):
    return (f"<b>{escape(m['nomi'])}</b> ({escape(m['turi'])})\n\n"
            f"{escape(m['tavsif'])}\n\n"
            f"Misol:\n<pre>{escape(m['misol'])}</pre>\n"
            f"Natija:\n<pre>{escape(m['natija'])}</pre>")


def bot_yaratish(token):
    bot = telebot.TeleBot(token, threaded=False)

    def mavzu_yubor(chat_id, kalit):
        database.korildi(kalit)
        bot.send_message(chat_id, matn(MAVZULAR[kalit]),
                         parse_mode="HTML", reply_markup=menyu())

    @bot.message_handler(commands=["start", "help"])
    def boshlash(xabar):
        bot.send_message(
            xabar.chat.id,
            "Salom! Mavzuni tanlang yoki Python haqida savol yozing.",
            reply_markup=menyu())

    @bot.callback_query_handler(func=lambda chaqiruv: True)
    def tugma_bosildi(chaqiruv):
        bot.answer_callback_query(chaqiruv.id)
        if chaqiruv.data in MAVZULAR:
            mavzu_yubor(chaqiruv.message.chat.id, chaqiruv.data)

    @bot.message_handler(content_types=["text"])
    def matn_keldi(xabar):
        kalit = qidir(xabar.text)
        if kalit in MAVZULAR:
            mavzu_yubor(xabar.chat.id, kalit)
        else:
            # Telegram bitta xabarda 4096 belgigacha qabul qiladi
            bot.send_message(xabar.chat.id, ai_javob(xabar.text)[:4000])

    return bot
