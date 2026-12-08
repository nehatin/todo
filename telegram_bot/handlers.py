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

from accounts.models import (
    TelegramProfile
)

'''
async def start_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):

    settings = BotSettings.objects.first()

    await update.message.reply_text(
        settings.start_message,
        reply_markup=get_main_keyboard()
    )
'''

async def start_handler(
        update,
        context):

    telegram_user = (
        update.effective_user
    )

    profile = (
        TelegramProfile.objects
        .filter(
            telegram_id=telegram_user.id
        )
        .first()
    )

    if profile:

        await update.message.reply_text(

            f"Здравствуйте, "
            f"{profile.user.username}!",

            reply_markup=
            get_main_keyboard()
        )

        return

    link_text = (
        "Для начала работы "
        "зарегистрируйтесь на сайте "
        "или войдите через Telegram."
    )

    await update.message.reply_text(
        link_text
    )


async def help_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):

    settings = BotSettings.objects.first()

    await update.message.reply_text(
        settings.help_message
    )


from .services import (
    get_user_by_telegram
)


async def tasks_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):

    user = get_user_by_telegram(
        update.effective_user.id
    )

    if not user:

        await update.message.reply_text(
            "Аккаунт не привязан."
        )

        return

    tasks = (
        Task.objects
        .filter(
            owner=user
        )[:20]
    )

    if not tasks:

        await update.message.reply_text(
            "У вас нет задач."
        )

        return

    text = ""

    for task in tasks:

        status = "✅" if task.is_done else "⏳"

        text += (
            f"{status} "
            f"{task.title}\n"
        )

    await update.message.reply_text(
        text
    )



async def random_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):

    user = get_user_by_telegram(
        update.effective_user.id
    )

    if not user:

        return

    tasks = list(
        Task.objects.filter(
            owner=user,
            is_done=False
        )
    )

    if not tasks:

        await update.message.reply_text(
            "Нет активных задач."
        )

        return

    task = random.choice(
        tasks
    )

    await update.message.reply_text(
        f"{task.title}\n\n"
        f"{task.description}"
    )



