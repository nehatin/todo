"""
Проверка Telegram Login Widget.
"""

import hashlib
import hmac

from django.conf import settings


def check_telegram_auth(data):
    """
    Проверка подписи Telegram.
    """

    data = data.copy()

    received_hash = data.get("hash")

    if not received_hash:
        return False

    data.pop("hash", None)

    data_check_string = "\n".join(

        f"{key}={value}"

        for key, value in sorted(data.items())
    )

    secret_key = hashlib.sha256(
        settings.BOT_TOKEN.encode()
    ).digest()

    calculated_hash = hmac.new(
        secret_key,
        data_check_string.encode(),
        hashlib.sha256
    ).hexdigest()

    return (
        calculated_hash
        == received_hash
    )
