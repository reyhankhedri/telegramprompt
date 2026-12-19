import asyncio
import logging

from telegram import Update
from telegram.ext import CallbackContext

from ai_processor import process_prompt
from keyboards import prompt_keyboard
from prompt_engine import create_prompt

logger = logging.getLogger(__name__)

HELP_TEXT = (
    "👋 به ربات ساخت پرامپت خوش آمدی.\n\n"
    "توضیح بده چه می‌خواهی:\n"
    "🖼 تصویر: «یک عکس از گربه فضانورد»\n"
    "💻 کد: «یک کد پایتون برای ماشین حساب»\n"
    "📝 متن: «یک متن درباره هوش مصنوعی»\n\n"
    "من یک پرامپت حرفه‌ای می‌سازم.\n"
    "با دکمه‌ی «تایید» آن را به انگلیسی ترجمه می‌کنم.\n"
    "با دکمه‌ی «ویرایش» می‌توانی درخواستت را عوض کنی."
)


async def start(update: Update, context: CallbackContext):
    context.user_data.clear()
    await update.message.reply_text(HELP_TEXT)


async def help_command(update: Update, context: CallbackContext):
    await update.message.reply_text(HELP_TEXT)


async def unknown_command(update: Update, context: CallbackContext):
    await update.message.reply_text("این دستور را نمی‌شناسم. /start را بزن.")


async def non_text(update: Update, context: CallbackContext):
    await update.message.reply_text("لطفاً فقط متن بفرست. /start را بزن.")


async def receive_message(update: Update, context: CallbackContext):
    professional_prompt = create_prompt(update.message.text)
    context.user_data["final_prompt"] = professional_prompt

    await update.message.reply_text(
        f"📝 پرامپت پیشنهادی:\n\n{professional_prompt}",
        reply_markup=prompt_keyboard(),
    )


async def prompt_button(update: Update, context: CallbackContext):
    query = update.callback_query
    await query.answer()

    if query.data == "edit":
        await query.edit_message_text("✏️ لطفاً درخواست جدیدت را بفرست.")
        return

    if query.data != "approve":
        return

    professional_prompt = context.user_data.get("final_prompt")
    if not professional_prompt:
        await query.edit_message_text("⚠️ پرامپتی پیدا نشد. /start را بزن.")
        return

    await query.edit_message_text("⏳ در حال ترجمه پرامپت به انگلیسی...")

    try:
        final_result = await asyncio.to_thread(process_prompt, professional_prompt)
    except Exception as exc:
        logger.exception("Translation failed")
        await query.edit_message_text(f"❌ خطا در ترجمه.\n\n{exc}\n\nدوباره تلاش کن.")
        return

    await query.edit_message_text(f"✅ پرامپت نهایی (انگلیسی):\n\n{final_result}")


async def on_error(update: object, context: CallbackContext):
    logger.error("Unhandled error", exc_info=context.error)
    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text("❌ خطایی رخ داد. دوباره تلاش کن.")
