from django.core.exceptions import ValidationError
from django.utils import timezone

RESERVED_NAMES = ('admin', 'me', 'root')


def validate_username(value):
    """Проверяет запрещено ли использовать данное имя пользователя."""

    if value in RESERVED_NAMES:
        raise ValidationError(
            f'{value} - запрещено использовать в качестве имени пользователя.'
        )


def validate_year(value):
    """
    Проверяет год издания произведения. Если он в будущем - возвращает ошибку.
    """

    if value > timezone.now().year:
        raise ValidationError('year - не может быть в будущем')
