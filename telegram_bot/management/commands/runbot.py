from django.core.management.base import (
    BaseCommand
)

from telegram_bot.models import (
    BotSettings
)

from telegram_bot.bot import (
    build_bot
)


class Command(BaseCommand):

    help = "Запуск Telegram бота"

    def handle(self, *args, **kwargs):

        settings = (
            BotSettings.objects
            .first()
        )

        if not settings:

            self.stdout.write(
                "Bot settings not found"
            )

            return

        bot = build_bot(
            settings.bot_token
        )

        bot.run_polling()



