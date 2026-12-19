from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def prompt_keyboard():

    keyboard = [
        [
            InlineKeyboardButton("✏️ ویرایش", callback_data="edit"),
            InlineKeyboardButton("✅ تایید", callback_data="approve")
        ]
    ]

    return InlineKeyboardMarkup(keyboard)