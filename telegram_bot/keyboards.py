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


def task_keyboard(task):

    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "✅ Выполнить",
                    callback_data=
                    f"done:{task.uuid}"
                )
            ],
            [
                InlineKeyboardButton(
                    "✏ Изменить",
                    callback_data=
                    f"edit:{task.uuid}"
                )
            ],
            [
                InlineKeyboardButton(
                    "🗑 Удалить",
                    callback_data=
                    f"delete:{task.uuid}"
                )
            ]
        ]
    )
