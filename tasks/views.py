"""
Представления приложения задач.
"""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseNotAllowed
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)
from django.utils import timezone

from .forms import TaskForm

from .models import (
    Task,
    TimePreset,
)

from .services import (
    get_five_random_tasks,
    get_two_random_tasks,
    get_random_task_for_preset,
)


@login_required
def home_view(request):
    """
    Главная страница.
    """

    important_only = (
        request.GET.get("important") == "1"
    )

    presets = (
        TimePreset.objects
        .filter(is_active=True)
        .order_by("minutes")
    )

    preset_blocks = []

    for preset in presets:

        preset_blocks.append({
            "preset": preset,
            "tasks": get_five_random_tasks(
                request.user,
                preset,
                important_only
            )
        })

    return render(
        request,
        "tasks/home.html",
        {
            "preset_blocks": preset_blocks,
            "important_only": important_only,
        }
    )


@login_required
def create_task_view(request):
    """
    Создание задачи.
    """

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(
                commit=False
            )

            task.owner = request.user

            task.save()

            messages.success(
                request,
                "Задача успешно создана."
            )

            return redirect(
                "home"
            )

    else:

        form = TaskForm()

    return render(
        request,
        "tasks/create_task.html",
        {
            "form": form
        }
    )


@login_required
def task_detail_view(
        request,
        uuid):
    """
    Просмотр задачи.
    """

    task = get_object_or_404(
        Task,
        uuid=uuid,
        owner=request.user,
    )

    return render(
        request,
        "tasks/task_detail.html",
        {
            "task": task
        }
    )


@login_required
def edit_task_view(
        request,
        uuid):
    """
    Редактирование задачи.
    """

    task = get_object_or_404(
        Task,
        uuid=uuid,
        owner=request.user,
    )

    if request.method == "POST":

        form = TaskForm(
            request.POST,
            instance=task
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Изменения сохранены."
            )

            return redirect(
                "task_detail",
                uuid=task.uuid
            )

    else:

        form = TaskForm(
            instance=task
        )

    return render(
        request,
        "tasks/edit_task.html",
        {
            "task": task,
            "form": form,
        }
    )


@login_required
def delete_task_view(
        request,
        uuid):
    """
    Мягкое удаление задачи.
    """

    if request.method != "POST":

        return HttpResponseNotAllowed(
            ["POST"]
        )

    task = get_object_or_404(
        Task,
        uuid=uuid,
        owner=request.user,
    )

    task.soft_delete()

    messages.success(
        request,
        "Задача удалена."
    )

    return redirect(
        "home"
    )


@login_required
def mark_done_view(
        request,
        uuid):
    """
    Отметить задачу выполненной.
    """

    if request.method != "POST":

        return HttpResponseNotAllowed(
            ["POST"]
        )

    task = get_object_or_404(
        Task,
        uuid=uuid,
        owner=request.user,
    )

    task.is_done = True
    task.done_at = timezone.now()

    task.save()

    messages.success(
        request,
        "Задача завершена."
    )

    return redirect(
        "task_detail",
        uuid=task.uuid
    )


@login_required
def preset_tasks_view(
        request,
        preset_id):
    """
    Полный список задач
    выбранного временного диапазона.
    """

    preset = get_object_or_404(
        TimePreset,
        id=preset_id
    )

    tasks = (
        Task.objects
        .filter(
            owner=request.user,
            preset=preset
        )
        .select_related(
            "priority",
            "preset"
        )
    )

    important_only = (
        request.GET.get("important")
        == "1"
    )

    if important_only:

        tasks = tasks.filter(
            priority__weight__lte=2
        )

    return render(
        request,
        "tasks/preset_tasks.html",
        {
            "preset": preset,
            "tasks": tasks,
            "important_only": important_only,
        }
    )


@login_required
def random_task_view(
        request,
        preset_id):
    """
    Одна случайная задача.
    """

    preset = get_object_or_404(
        TimePreset,
        id=preset_id
    )

    task = get_random_task_for_preset(
        request.user,
        preset
    )

    return render(
        request,
        "tasks/random_task.html",
        {
            "preset": preset,
            "task": task,
        }
    )


@login_required
def random_two_tasks_view(
        request,
        preset_id):
    """
    Две случайные задачи.
    """

    preset = get_object_or_404(
        TimePreset,
        id=preset_id
    )

    tasks = get_two_random_tasks(
        request.user,
        preset
    )

    return render(
        request,
        "tasks/random_two_tasks.html",
        {
            "preset": preset,
            "tasks": tasks,
        }
    )
