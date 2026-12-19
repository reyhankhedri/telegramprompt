import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request  # noqa: E402
from telegram import Update  # noqa: E402

from bot import build_application  # noqa: E402

app = Flask(__name__)
telegram_app = build_application()


async def _handle(data):
    await telegram_app.initialize()
    try:
        update = Update.de_json(data, telegram_app.bot)
        await telegram_app.process_update(update)
    finally:
        await telegram_app.shutdown()


@app.post("/api/webhook")
def webhook():
    secret = os.getenv("WEBHOOK_SECRET", "")
    header = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
    if secret and header != secret:
        return "forbidden", 403

    asyncio.run(_handle(request.get_json(force=True)))
    return "ok", 200
