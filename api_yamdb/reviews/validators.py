from django.core.exceptions import ValidationError
from django.utils import timezone

from django.conf import settings


def username_not_in_reserved_names(value):
    """Проверяет запрещено ли использовать данное имя пользователя."""

    if value in settings.RESERVED_NAMES:
        raise ValidationError(
            f'{value} - запрещено использовать в качестве имени пользователя.'
        )


def year_not_in_the_future(value):
    """
    Проверяет год издания произведения. Если он в будущем - возвращает ошибку.
    """

    if value > timezone.now().year:
        raise ValidationError('year - не может быть в будущем')
