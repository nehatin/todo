"""
Обработчики Telegram-бота.
"""

import random

from telegram import Update

from telegram.ext import (
    ContextTypes,
    ConversationHandler,
)

from tasks.models import (
    Task,
    Priority,
)

from accounts.models import (
    TelegramProfile,
)

from .models import (
    BotSettings,
)

from .services import (
    get_user_by_telegram,
)

from .keyboards import (
    get_main_keyboard,
    task_keyboard,
)

from .states import (
    TASK_TITLE,
    TASK_DESCRIPTION,
    TASK_PRIORITY,
    TASK_DURATION,
)


async def start_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):
    """
    Команда /start
    """

    telegram_user = (
        update.effective_user
    )

    profile = (
        TelegramProfile.objects
        .filter(
            telegram_id=telegram_user.id
        )
        .select_related("user")
        .first()
    )

    if profile:

        await update.message.reply_text(
            f"Здравствуйте, "
            f"{profile.user.username}!",
            reply_markup=get_main_keyboard()
        )

        return

    await update.message.reply_text(
        "Аккаунт не привязан.\n\n"
        "Сначала зарегистрируйтесь на сайте "
        "и привяжите Telegram."
    )


async def help_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):
    """
    Команда /help
    """

    settings = (
        BotSettings.objects
        .first()
    )

    if settings:

        await update.message.reply_text(
            settings.help_message
        )

    else:

        await update.message.reply_text(
            "/tasks\n"
            "/random\n"
            "/new"
        )


async def tasks_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):
    """
    Команда /tasks
    """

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
        )
        .order_by(
            "-created_at"
        )[:20]
    )

    if not tasks:

        await update.message.reply_text(
            "У вас пока нет задач."
        )

        return

    text = "Ваши задачи:\n\n"

    for task in tasks:

        status = (
            "✅"
            if task.is_done
            else "⏳"
        )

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
    """
    Команда /random
    """

    user = get_user_by_telegram(
        update.effective_user.id
    )

    if not user:

        await update.message.reply_text(
            "Аккаунт не привязан."
        )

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
        f"{task.description}",

        reply_markup=
        task_keyboard(task)
    )


async def new_task_start(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE):
    """
