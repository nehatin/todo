from django.db import models


class BotSettings(models.Model):
    """
    Глобальные настройки бота.

    В системе должна существовать
    только одна запись.
    """

    bot_token = models.CharField(
        max_length=300
    )

    bot_username = models.CharField(
        max_length=255
    )

    is_enabled = models.BooleanField(
        default=True
    )

    start_message = models.TextField(
        default="Добро пожаловать в TODO."
    )

    help_message = models.TextField(
        default="Список команд."
    )

    no_tasks_message = models.TextField(
        default="У вас пока нет задач."
    )

    def __str__(self):
        return "Настройки Telegram"


class BotMenuButton(models.Model):
    """
    Кнопки главного меню.

    Можно редактировать
    из админки.
    """

    text = models.CharField(
        max_length=100
    )

    callback = models.CharField(
        max_length=100
    )

    sort_order = models.PositiveIntegerField(
        default=0
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = [
            "sort_order"
        ]

    def __str__(self):
        return self.text
