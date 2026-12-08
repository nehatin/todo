import random

from telegram import Update

from telegram.ext import ContextTypes

from tasks.models import (
    Task,
)

from .models import (
    BotSettings,
)

from .keyboards import (
    get_main_keyboard,
)


async def start_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):

    settings = BotSettings.objects.first()

    await update.message.reply_text(
        settings.start_message,
        reply_markup=get_main_keyboard()
    )


async def help_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):

    settings = BotSettings.objects.first()

    await update.message.reply_text(
        settings.help_message
    )
