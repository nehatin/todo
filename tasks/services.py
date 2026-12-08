import random

from .models import Task


def get_random_task_for_preset(
        user,
        preset,
        important_only=False):
    """
    Возвращает одну случайную задачу.
    """

    queryset = Task.objects.filter(
        owner=user,
        preset=preset
    )

    if important_only:

        queryset = queryset.filter(
            priority__weight__lte=2
        )

    tasks = list(queryset)

    if not tasks:
        return None

    return random.choice(tasks)


def get_two_random_tasks(
        user,
        preset,
        important_only=False):
    """
    Возвращает две случайные задачи.
    """

    queryset = Task.objects.filter(
        owner=user,
        preset=preset
    )

    if important_only:

        queryset = queryset.filter(
            priority__weight__lte=2
        )

    tasks = list(queryset)

    if not tasks:
        return []

    count = min(
        2,
        len(tasks)
    )

    return random.sample(
        tasks,
        count
    )


def get_five_random_tasks(
        user,
        preset,
        important_only=False):
    """
    Пять случайных задач.
    """

    queryset = Task.objects.filter(
        owner=user,
        preset=preset
    )

    if important_only:

        queryset = queryset.filter(
            priority__weight__lte=2
        )

    tasks = list(queryset)

    if not tasks:
        return []

    count = min(
        5,
        len(tasks)
    )

    return random.sample(
        tasks,
        count
    )
