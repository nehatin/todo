from django.urls import path

from .views import (
    home_view,
    create_task_view,
    task_detail_view,
    edit_task_view,
    delete_task_view,
    mark_done_view,
    preset_tasks_view,
    random_task_view,
    random_two_tasks_view,
)

urlpatterns = [

    path(
        "",
        home_view,
        name="home"
    ),

    path(
        "task/create/",
        create_task_view,
        name="task_create"
    ),

    path(
        "task/<uuid:uuid>/",
        task_detail_view,
        name="task_detail"
    ),

    path(
        "task/<uuid:uuid>/edit/",
        edit_task_view,
        name="task_edit"
    ),

    path(
        "task/<uuid:uuid>/delete/",
        delete_task_view,
        name="task_delete"
    ),

    path(
        "task/<uuid:uuid>/done/",
        mark_done_view,
        name="task_done"
    ),

    path(
        "preset/<int:preset_id>/",
        preset_tasks_view,
        name="preset_tasks"
    ),

    path(
        "preset/<int:preset_id>/random/",
        random_task_view,
        name="random_task"
    ),

    path(
        "preset/<int:preset_id>/two/",
        random_two_tasks_view,
        name="random_two_tasks"
    ),
]
