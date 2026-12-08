import hashlib
import hmac

from django.conf import settings


def check_telegram_auth(data):
    """
    Проверка подписи Telegram Login Widget.

    Обязательно для безопасности.
    """

    received_hash = data.pop("hash")

    data_check_string = "\n".join(
        f"{key}={value}"
        for key, value
        in sorted(data.items())
    )

    secret_key = hashlib.sha256(
        settings.BOT_TOKEN.encode()
    ).digest()

    calculated_hash = hmac.new(
        secret_key,
        data_check_string.encode(),
        hashlib.sha256
    ).hexdigest()

    return calculated_hash == received_hash
