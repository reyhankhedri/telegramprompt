import os

from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()

if not TOKEN:
    raise RuntimeError(
        "TELEGRAM_BOT_TOKEN is not set. Put it in the .env file next to bot.py."
    )
