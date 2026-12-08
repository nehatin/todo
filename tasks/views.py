import random

from django.contrib import messages

from django.contrib.auth.decorators import login_required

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


@login_required
def home_view(request):
    """
    Главная страница.

    Показывает:
    - все пресеты;
    - по 5 случайных задач;
    - фильтр важных задач.
    """

    important_only = (
        request.GET.get("important")
        == "1"
    )

    presets = (
        TimePreset.objects
        .filter(is_active=True)
        .order_by("minutes")
    )

    preset_blocks = []

    for preset in presets:

        queryset = Task.objects.filter(
            owner=request.user,
            preset=preset
        )

        if important_only:

            queryset = queryset.filter(
                priority__weight__lte=2
            )

        task_list = list(queryset)

        if task_list:

            random_tasks = random.sample(
                task_list,
                min(5, len(task_list))
            )

        else:

            random_tasks = []

        preset_blocks.append({
            "preset": preset,
            "tasks": random_tasks,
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

        form = TaskForm(
            request.POST
        )

        if form.is_valid():

            task = form.save(
                commit=False
            )

            task.owner = request.user

            task.save()

            messages.success(
                request,
                "Задача создана."
            )

            return redirect("/")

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
        owner=request.user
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
    Редактирование.
    """

    task = get_object_or_404(
        Task,
        uuid=uuid,
        owner=request.user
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
            "form": form,
            "task": task,
        }
    )


@login_required
def delete_task_view(
        request,
        uuid):
    """
    Мягкое удаление задачи.
    """

    task = get_object_or_404(
        Task,
        uuid=uuid,
        owner=request.user
    )

    task.soft_delete()

    messages.success(
        request,
        "Задача удалена."
    )

    return redirect("/")
@login_required
def mark_done_view(
        request,
        uuid):
    """
    Отметить выполненной.
    """

    task = get_object_or_404(
        Task,
        uuid=uuid,
        owner=request.user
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
    выбранного диапазона.
    """

    preset = get_object_or_404(
        TimePreset,
        id=preset_id
    )

    tasks = Task.objects.filter(
        owner=request.user,
        preset=preset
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

    tasks = list(
        Task.objects.filter(
            owner=request.user,
            preset=preset
        )
    )

    task = None

    if tasks:
        task = random.choice(
            tasks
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

    tasks = list(
        Task.objects.filter(
            owner=request.user,
            preset=preset
        )
    )

    if tasks:

        selected = random.sample(
            tasks,
            min(
                2,
                len(tasks)
            )
        )

    else:

        selected = []

    return render(
        request,
        "tasks/random_two_tasks.html",
        {
            "preset": preset,
            "tasks": selected,
        }
    )
