from django.contrib import admin

from .models import (
    BotSettings,
    BotMenuButton,
)


@admin.register(BotSettings)
class BotSettingsAdmin(admin.ModelAdmin):

    pass


@admin.register(BotMenuButton)
class BotMenuButtonAdmin(admin.ModelAdmin):

    list_display = (
        "text",
        "callback",
        "sort_order",
        "is_active",
    )

    list_editable = (
        "sort_order",
        "is_active",
    )
