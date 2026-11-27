"""Hostingga joylagandan keyin BIR MARTA ishga tushiring."""
import os
from pathlib import Path

import telebot
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

bot = telebot.TeleBot(os.environ["BOT_TOKEN"])
manzil = os.environ["SITE_URL"].rstrip("/") + "/telegram"
bot.remove_webhook()
print(bot.set_webhook(url=manzil, secret_token=os.environ["WEBHOOK_SECRET"]))
