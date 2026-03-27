import secrets
import string

from django.conf import settings


def generate_confirmation_code(
        max_length: int = settings.CONFIRMATION_CODE_LENGTH) -> str:
    """Функция для генерации кодов подтверждения."""

    chars = string.ascii_letters + string.digits
    return ''.join(secrets.choice(chars) for _ in range(max_length))
