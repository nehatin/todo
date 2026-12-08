from telegram import InlineKeyboardButton
from telegram import InlineKeyboardMarkup

from .models import BotMenuButton


def get_main_keyboard():
    """
    Генерирует клавиатуру
    из админки.
    """

    buttons = []

    for item in (
        BotMenuButton.objects
        .filter(is_active=True)
    ):

        buttons.append([
            InlineKeyboardButton(
                text=item.text,
                callback_data=item.callback
            )
        ])

    return InlineKeyboardMarkup(
        buttons
    )
