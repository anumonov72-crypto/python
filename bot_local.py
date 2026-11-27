"""Botni o'z kompyuteringizda sinash (polling)."""
import os
from pathlib import Path

from dotenv import load_dotenv

import database
from bot import bot_yaratish

load_dotenv(Path(__file__).parent / ".env")
database.yaratish()

bot = bot_yaratish(os.environ["BOT_TOKEN"])
bot.remove_webhook()  # webhook va polling bir vaqtda ishlamaydi
print("Bot ishga tushdi. To'xtatish: Ctrl+C")
bot.infinity_polling()
