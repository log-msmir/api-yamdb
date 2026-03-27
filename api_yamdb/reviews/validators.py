from django.core.exceptions import ValidationError


RESERVED_NAMES = ('admin', 'me', 'root')


def validate_username(value):
    """Проверяет запрещено ли использовать данное имя пользователя."""

    if value in RESERVED_NAMES:
        raise ValidationError(
            f'{value} - запрещено использовать в качестве имени пользователя.'
        )
