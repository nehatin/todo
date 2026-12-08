from telegram.ext import (
    Application,
    CommandHandler,
)

from .handlers import (
    start_handler,
    help_handler,
    tasks_handler,
    random_handler,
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
    ],
)




def build_bot(token):

    app = (
        Application
        .builder()
        .token(token)
        .build()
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
