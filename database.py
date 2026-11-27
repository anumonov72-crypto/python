import sqlite3
from pathlib import Path

DB_YOLI = Path(__file__).parent / "bot.db"


def _sorov(sql, qiymatlar=()):
    ulanish = sqlite3.connect(DB_YOLI)
    try:
        with ulanish:  # o'zgarishlarni avtomatik saqlaydi
            return ulanish.execute(sql, qiymatlar).fetchall()
    finally:
        ulanish.close()


def yaratish():
    _sorov("""CREATE TABLE IF NOT EXISTS statistika (
                  kalit TEXT PRIMARY KEY,
                  soni  INTEGER NOT NULL DEFAULT 0)""")


def korildi(kalit):
    _sorov("""INSERT INTO statistika (kalit, soni) VALUES (?, 1)
              ON CONFLICT(kalit) DO UPDATE SET soni = soni + 1""", (kalit,))


def mashhurlar(chegara=3):
    return _sorov("SELECT kalit, soni FROM statistika "
                  "ORDER BY soni DESC LIMIT ?", (chegara,))
