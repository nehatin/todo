from django.db import models
from django.contrib.auth.models import User


class TelegramProfile(models.Model):
    """
    Связь Django пользователя
    с Telegram аккаунтом.
    """

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="telegram_profile"
    )

    telegram_id = models.BigIntegerField(
        unique=True,
        verbose_name="Telegram ID"
    )

    username = models.CharField(
        max_length=255,
        blank=True
    )

    first_name = models.CharField(
        max_length=255,
        blank=True
    )

    last_name = models.CharField(
        max_length=255,
        blank=True
    )

    linked_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username}"


telegram_auth_hash = models.CharField(
    max_length=255,
    blank=True
)
