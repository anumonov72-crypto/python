# Python Bot

Python funksiyalari va ma'lumot turlarini o'rgatuvchi sayt + Telegram bot.

## Kompyuterda ishga tushirish (Windows)
1. `python -m venv venv`
2. `venv\Scripts\python -m pip install -r requirements.txt`
3. `venv\Scripts\python app.py`  ->  http://127.0.0.1:5000
4. `copy .env.example .env`, so'ng .env ichiga BOT_TOKEN (va xohlasangiz GEMINI_API_KEY) yozing
5. Yangi terminalda: `venv\Scripts\python bot_local.py`

macOS/Linux: `python3 -m venv venv`, keyin `venv/bin/python ...`, `cp .env.example .env`

## PythonAnywhere'ga joylash
1. Bepul (Beginner) hisob oching.
2. Loyiha fayllarini /home/LOGIN/python_bot papkasiga yuklang.
3. Bash konsolda: `cd ~/python_bot` va `pip3.13 install --user -r requirements.txt`
4. Web bo'limi: Add a new web app -> Manual configuration -> Python 3.13.
5. WSGI faylidagi hamma narsani shunga almashtiring:

       import sys
       sys.path.insert(0, "/home/LOGIN/python_bot")
       from app import app as application

6. Serverdagi .env faylida BOT_TOKEN, GEMINI_API_KEY, SITE_URL va WEBHOOK_SECRET
   (faqat harf, raqam, _ va -) ni to'ldiring.
7. Web bo'limida Reload bosing, so'ng konsolda: `python3.13 set_webhook.py`
8. Web app muddati 1 oy: har oy Web bo'limida muddatni uzaytiring.

Eslatma: serverga webhook o'rnatilgach, bot_local.py ni ishga tushirsangiz
webhook o'chadi. Keyin set_webhook.py ni qayta ishga tushiring
(yoki sinov uchun alohida bot oching).

## Yangi mavzu qo'shish
data.py ichidagi MAVZULAR lug'atiga bitta yozuv qo'shing.
Sayt va bot tugmalari o'zi yangilanadi.
