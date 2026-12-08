"""
Модели приложения задач.
"""

import uuid

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

from .managers import ActiveTaskManager


class TimePreset(models.Model):
    """
    Пресеты времени выполнения задач.
    """

    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название"
    )

    minutes = models.PositiveIntegerField(
        unique=True,
        verbose_name="Количество минут"
    )

    sort_order = models.PositiveIntegerField(
        default=0
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["minutes"]

        verbose_name = "Пресет времени"
        verbose_name_plural = "Пресеты времени"

    def __str__(self):
        return self.name


class Priority(models.Model):
    """
    Приоритет задачи.
    """

    name = models.CharField(
        max_length=100,
        unique=True
    )

    color = models.CharField(
        max_length=30,
        default="secondary"
    )

    weight = models.PositiveIntegerField(
        default=100
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["weight"]

        verbose_name = "Приоритет"
        verbose_name_plural = "Приоритеты"

    def __str__(self):
        return self.name


class ReminderPreset(models.Model):
    """
    Пока задел под будущие напоминания.
    """

    name = models.CharField(
        max_length=100
    )

    minutes_before = models.PositiveIntegerField()

    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        verbose_name = "Пресет напоминания"
        verbose_name_plural = "Пресеты напоминаний"

    def __str__(self):
        return self.name


class Task(models.Model):
    """
    Основная модель задачи.
    """

    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks"
    )

    title = models.CharField(
        max_length=255,
        verbose_name="Название"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание"
    )

    priority = models.ForeignKey(
        Priority,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    duration_minutes = models.PositiveIntegerField(
        verbose_name="Длительность"
    )

    preset = models.ForeignKey(
        TimePreset,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="tasks"
    )

    is_done = models.BooleanField(
        default=False
    )

    done_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    is_deleted = models.BooleanField(
        default=False
    )

    deleted_at = models.DateTimeField(
        null=True,
        blank=True
    )

    # задел на v0.2

    deadline = models.DateTimeField(
        null=True,
        blank=True
    )

    reminder_preset = models.ForeignKey(
        ReminderPreset,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    notification_sent = models.BooleanField(
        default=False
    )

    objects = ActiveTaskManager()

    all_objects = models.Manager()

    class Meta:
        ordering = ["-created_at"]

        verbose_name = "Задача"
        verbose_name_plural = "Задачи"

    def clean(self):
        """
        Серверная валидация.
        """

        if self.duration_minutes < 1:
            raise ValidationError(
                "Время выполнения должно быть больше нуля."
            )

    def save(self, *args, **kwargs):

        self.full_clean()

        preset = (
            TimePreset.objects
            .filter(
                is_active=True,
                minutes__gte=self.duration_minutes
            )
            .order_by("minutes")
            .first()
        )

        if preset is None:
            preset = (
                TimePreset.objects
                .filter(is_active=True)
                .order_by("-minutes")
                .first()
            )

        self.preset = preset

        super().save(*args, **kwargs)

    def soft_delete(self):

        from django.utils import timezone

        self.is_deleted = True
        self.deleted_at = timezone.now()

        self.save()

    def __str__(self):
        return self.title
