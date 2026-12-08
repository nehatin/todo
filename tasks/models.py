import uuid

from django.db import models

from django.contrib.auth.models import User


class ActiveTaskManager(models.Manager):
    """
    Менеджер возвращает только
    не удаленные задачи.

    Используется по умолчанию
    во всем проекте.
    """

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .filter(is_deleted=False)
        )


class TimePreset(models.Model):
    """
    Временной диапазон.

    Настраивается из админки.

    Примеры:

    5 минут
    15 минут
    1 час
    День
    Неделя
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

        ordering = [
            "minutes"
        ]

        verbose_name = "Пресет времени"

        verbose_name_plural = "Пресеты времени"

    def __str__(self):
        return self.name


class Priority(models.Model):
    """
    Приоритеты не хардкодим.

    Админ может создавать новые.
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

        ordering = [
            "weight"
        ]

        verbose_name = "Приоритет"

        verbose_name_plural = "Приоритеты"

    def __str__(self):
        return self.name


class Task(models.Model):
    """
    Главная модель задачи.
    """

    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    owner = models.ForeignKey(
        User,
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
        verbose_name="Фактическая длительность"
    )

    preset = models.ForeignKey(
        TimePreset,
        null=True,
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

    deleted_at = models.DateTimeField(
        null=True,
        blank=True
    )

    is_deleted = models.BooleanField(
        default=False
    )

    objects = ActiveTaskManager()

    all_objects = models.Manager()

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
    


    class Meta:

        ordering = [
            "-created_at"
        ]

        verbose_name = "Задача"

        verbose_name_plural = "Задачи"

    def save(self, *args, **kwargs):
        """
        Автоматически определяем
        ближайший больший пресет.

        Введено 12 минут
        → попадает в 15 минут.

        Введено 44 минуты
        → попадает в 60 минут.

        Введено 4 дня
        → в неделю.
        """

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
                .filter(
                    is_active=True
                )
                .order_by("-minutes")
                .first()
            )

        self.preset = preset

        super().save(
            *args,
            **kwargs
        )

    def soft_delete(self):
        """
        Мягкое удаление.
        """

        from django.utils import timezone

        self.is_deleted = True

        self.deleted_at = timezone.now()

        self.save()

    def __str__(self):

        return f"{self.title}"


class ReminderPreset(models.Model):

    name = models.CharField(
        max_length=100
    )

    minutes_before = models.PositiveIntegerField()

    is_active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.name



'''  воткнуть куда-то?
snooze_until = models.DateTimeField(
    null=True,
    blank=True
)

'''

