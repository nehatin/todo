from django.contrib import admin

from .models import TelegramProfile


@admin.register(TelegramProfile)
class TelegramProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "telegram_id",
        "username",
        "linked_at",
    )

    search_fields = (
        "user__username",
        "username",
        "telegram_id",
    )
