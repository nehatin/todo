from tasks.models import TimePreset

TimePreset.objects.get_or_create(
    name="5 минут",
    minutes=5
)

TimePreset.objects.get_or_create(
    name="15 минут",
    minutes=15
)

TimePreset.objects.get_or_create(
    name="1 час",
    minutes=60
)

TimePreset.objects.get_or_create(
    name="3 часа",
    minutes=180
)

TimePreset.objects.get_or_create(
    name="1 день",
    minutes=1440
)

TimePreset.objects.get_or_create(
    name="2 дня",
    minutes=2880
)

TimePreset.objects.get_or_create(
    name="1 неделя",
    minutes=10080
)

from tasks.models import Priority

Priority.objects.get_or_create(
    name="Критический",
    color="danger",
    weight=1
)

Priority.objects.get_or_create(
    name="Высокий",
    color="warning",
    weight=2
)

Priority.objects.get_or_create(
    name="Средний",
    color="primary",
    weight=3
)

Priority.objects.get_or_create(
    name="Низкий",
    color="secondary",
    weight=4
)

python manage.py makemigrations tasks

python manage.py migrate



