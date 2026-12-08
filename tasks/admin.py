from django.contrib import admin

from .models import (
    Task,
    TimePreset,
    Priority,
)


@admin.register(TimePreset)
class TimePresetAdmin(admin.ModelAdmin):
    """
    Управление временными пресетами.
    """

    list_display = (
        "name",
        "minutes",
        "sort_order",
        "is_active",
    )

    list_editable = (
        "sort_order",
        "is_active",
    )

    ordering = (
        "minutes",
    )


@admin.register(Priority)
class PriorityAdmin(admin.ModelAdmin):
    """
    Управление приоритетами.
    """

    list_display = (
        "name",
        "weight",
        "color",
        "is_active",
    )

    list_editable = (
        "weight",
        "color",
        "is_active",
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "owner",
        "priority",
        "preset",
        "duration_minutes",
        "is_done",
        "created_at",
    )

    list_filter = (
        "priority",
        "preset",
        "is_done",
    )

    search_fields = (
        "title",
        "description",
        "owner__username",
    )

    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
    )

    date_hierarchy = "created_at"
