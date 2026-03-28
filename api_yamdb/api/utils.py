import secrets
import string

from django.conf import settings


def generate_confirmation_code(
        max_length: int = settings.CONFIRMATION_CODE_LENGTH,
        testing: bool = False) -> str:
    """
    Функция для генерации кодов подтверждения.
    Для тестирования выделен код 0.
    """

    chars = string.ascii_letters + string.digits
    return ("0" if testing else
            ''.join(secrets.choice(chars) for _ in range(max_length)))
