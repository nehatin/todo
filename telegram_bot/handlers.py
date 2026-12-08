import random

from telegram import Update

from telegram.ext import ContextTypes

from telegram.ext import (
    ConversationHandler,
    MessageHandler,
    filters,
)

from telegram.ext import (
    CallbackQueryHandler
)

from tasks.models import (
    Task, Priority,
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


from .states import (
    TASK_TITLE,
    TASK_DESCRIPTION,
    TASK_PRIORITY,
    TASK_DURATION,
)

await update.message.reply_text(

    f"{task.title}\n\n"
    f"{task.description}",

    reply_markup=
    task_keyboard(task)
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


async def new_task_start(
        update,
        context):

    await update.message.reply_text(
        "Введите название задачи:"
    )

    return TASK_TITLE


async def task_title_step(
        update,
        context):

    context.user_data[
        "task_title"
    ] = update.message.text

    await update.message.reply_text(
        "Введите описание:"
    )

    return TASK_DESCRIPTION


async def task_description_step(
        update,
        context):

    context.user_data[
        "task_description"
    ] = update.message.text

    priorities = (
        Priority.objects
        .filter(
            is_active=True
        )
    )

    text = "Выберите приоритет:\n"

    for item in priorities:

        text += (
            f"{item.id}. "
            f"{item.name}\n"
        )

    await update.message.reply_text(
        text
    )

    return TASK_PRIORITY


async def task_priority_step(
        update,
        context):

    context.user_data[
        "priority_id"
    ] = int(
        update.message.text
    )

    await update.message.reply_text(
        "Введите длительность в минутах:"
    )

    return TASK_DURATION


async def task_duration_step(
        update,
        context):

    duration = int(
        update.message.text
    )

    telegram_id = (
        update.effective_user.id
    )

    user = get_user_by_telegram(
        telegram_id
    )

    priority = (
        Priority.objects
        .get(
            id=context.user_data[
                "priority_id"
            ]
        )
    )

    task = Task.objects.create(

        owner=user,

        title=context.user_data[
            "task_title"
        ],

        description=context.user_data[
            "task_description"
        ],

        priority=priority,

        duration_minutes=duration
    )

    await update.message.reply_text(
        f"Задача '{task.title}' создана."
    )

    return ConversationHandler.END


async def cancel_task(
        update,
        context):

    await update.message.reply_text(
        "Создание отменено."
    )

    return ConversationHandler.END


async def callback_handler(
        update,
        context):

    query = update.callback_query

    await query.answer()

    action, task_uuid = (
        query.data.split(":")
    )

    task = Task.objects.filter(
        uuid=task_uuid
    ).first()

    if not task:
        return

    if action == "done":

        task.is_done = True

        task.save()

        await query.edit_message_text(
            f"✅ {task.title}"
        )

    elif action == "delete":

        task.soft_delete()

        await query.edit_message_text(
            "Задача удалена."
        )




