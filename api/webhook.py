import asyncio
import logging
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request  # noqa: E402
from telegram import Update  # noqa: E402

from bot import build_application  # noqa: E402

logger = logging.getLogger(__name__)

app = Flask(__name__)


async def _handle(data):
    telegram_app = build_application()
    await telegram_app.initialize()
    try:
        update = Update.de_json(data, telegram_app.bot)
        await telegram_app.process_update(update)
    finally:
        await telegram_app.shutdown()


def _process(data):
    try:
        asyncio.run(_handle(data))
    except Exception:
        logger.exception("Failed to process update")


@app.post("/api/webhook")
def webhook():
    secret = os.getenv("WEBHOOK_SECRET", "")
    header = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
    if secret and header != secret:
        return "forbidden", 403

    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict) or "update_id" not in data:
        return "ok", 200

    # Answer Telegram at once, then do the slow work (translation) in the background.
    threading.Thread(target=_process, args=(data,), daemon=True).start()
    return "ok", 200
