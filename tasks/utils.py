from .models import TimePreset


def get_matching_preset(
        duration_minutes):
    """
    Найти ближайший больший промежуток.
    """

    preset = (
        TimePreset.objects
        .filter(
            minutes__gte=duration_minutes,
            is_active=True
        )
        .order_by("minutes")
        .first()
    )

    if preset:
        return preset

    return (
        TimePreset.objects
        .filter(
            is_active=True
        )
        .order_by("-minutes")
        .first()
    )
