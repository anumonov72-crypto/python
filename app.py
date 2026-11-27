import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, abort, render_template, request

import database
from ai import ai_javob
from data import MAVZULAR, qidir

load_dotenv(Path(__file__).parent / ".env")
database.yaratish()
app = Flask(__name__)

TOKEN = os.getenv("BOT_TOKEN")
SECRET = os.getenv("WEBHOOK_SECRET")


@app.route("/")
def bosh_sahifa():
    return render_template("index.html", mavzular=MAVZULAR,
                           mashhurlar=database.mashhurlar())


@app.route("/mavzu/<kalit>")
def mavzu_sahifa(kalit):
    if kalit not in MAVZULAR:
        abort(404)
    database.korildi(kalit)
    return render_template("mavzu.html", m=MAVZULAR[kalit])


@app.route("/savol", methods=["POST"])
def savol():
    sorov = request.form.get("savol", "").strip()
    if qidir(sorov) in MAVZULAR:
        database.korildi(qidir(sorov))
        return render_template("mavzu.html", m=MAVZULAR[qidir(sorov)])
    javob = ai_javob(sorov) if sorov else "Savol yozing."
    return render_template("javob.html", savol=sorov, javob=javob)


# Telegram xabarlari hostingda shu manzilga keladi (webhook)
if TOKEN and SECRET:
    import telebot
    from bot import bot_yaratish

    bot = bot_yaratish(TOKEN)

    @app.route("/telegram", methods=["POST"])
    def telegram_webhook():
        if request.headers.get("X-Telegram-Bot-Api-Secret-Token") != SECRET:
            abort(403)
        yangilik = telebot.types.Update.de_json(request.get_data(as_text=True))
        bot.process_new_updates([yangilik])
        return "OK"


if __name__ == "__main__":
    app.run(debug=True)  # debug faqat o'z kompyuteringizda
