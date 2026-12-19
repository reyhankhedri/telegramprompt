import asyncio
import logging
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request  # noqa: E402
from telegram import Update  # noqa: E402

from bot import build_application  # noqa: E402

try:
    from vercel.cache.context import get_context as _get_vercel_context
except ImportError:
    _get_vercel_context = None

logger = logging.getLogger(__name__)

app = Flask(__name__)


async def _handle(data):
    try:
        telegram_app = build_application()
        await telegram_app.initialize()
        try:
            update = Update.de_json(data, telegram_app.bot)
            await telegram_app.process_update(update)
        finally:
            await telegram_app.shutdown()
    except Exception:
        logger.exception("Failed to process update")


def _run_in_thread(coro):
    try:
        asyncio.run(coro)
    except Exception:
        logger.exception("Failed to process update")


def _schedule(data):
    coro = _handle(data)

    # On Vercel, waitUntil keeps the function alive until this finishes after
    # the response is sent. Locally there is no such hook, so use a thread.
    wait_until = None
    if _get_vercel_context is not None:
        wait_until = _get_vercel_context().wait_until

    if wait_until is not None:
        try:
            wait_until(coro)
            return
        except Exception:
            logger.exception("waitUntil failed, falling back to thread")

    threading.Thread(target=_run_in_thread, args=(coro,), daemon=True).start()


@app.post("/api/webhook")
def webhook():
    secret = os.getenv("WEBHOOK_SECRET", "")
    header = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
    if secret and header != secret:
        return "forbidden", 403

    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict) or "update_id" not in data:
        return "ok", 200

    # Answer Telegram at once, then do the slow work (translation) after the response.
    _schedule(data)
    return "ok", 200
