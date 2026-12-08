from accounts.models import TelegramProfile


def get_user_by_telegram(
        telegram_id):

    profile = (
        TelegramProfile.objects
        .filter(
            telegram_id=telegram_id
        )
        .select_related("user")
        .first()
    )

    if not profile:
        return None

    return profile.user
