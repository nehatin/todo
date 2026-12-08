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

    return app
