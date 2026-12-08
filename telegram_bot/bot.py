"""
Сборка и запуск Telegram-бота.
"""

from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ConversationHandler,
    MessageHandler,
    filters,
)

from .handlers import (
    start_handler,
    help_handler,
    tasks_handler,
    random_handler,
    callback_handler,
    new_task_start,
    task_title_step,
    task_description_step,
    task_priority_step,
    task_duration_step,
    cancel_task,
)

from .states import (
    TASK_TITLE,
    TASK_DESCRIPTION,
    TASK_PRIORITY,
    TASK_DURATION,
)


def build_bot(token):
    """
    Создает экземпляр Telegram-бота.
    """

    app = (
        Application
        .builder()
        .token(token)
        .build()
    )

    task_conversation = ConversationHandler(

        entry_points=[
            CommandHandler(
                "new",
                new_task_start
            )
        ],

        states={

            TASK_TITLE: [
                MessageHandler(
                    filters.TEXT
                    & ~filters.COMMAND,
                    task_title_step
                )
            ],

            TASK_DESCRIPTION: [
                MessageHandler(
                    filters.TEXT
                    & ~filters.COMMAND,
                    task_description_step
                )
            ],

            TASK_PRIORITY: [
                MessageHandler(
                    filters.TEXT
                    & ~filters.COMMAND,
                    task_priority_step
                )
            ],

            TASK_DURATION: [
                MessageHandler(
                    filters.TEXT
                    & ~filters.COMMAND,
                    task_duration_step
                )
            ],
        },

        fallbacks=[
            CommandHandler(
                "cancel",
                cancel_task
            )
        ]
    )

    app.add_handler(
        CommandHandler(
            "start",
            start_handler
        )
    )

    app.add_handler(
        CommandHandler(
            "help",
            help_handler
        )
    )

    app.add_handler(
        CommandHandler(
            "tasks",
            tasks_handler
        )
    )

    app.add_handler(
        CommandHandler(
            "random",
            random_handler
        )
    )

    app.add_handler(
        task_conversation
    )

    app.add_handler(
        CallbackQueryHandler(
            callback_handler
        )
    )

    return app
