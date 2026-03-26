from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.validators import ASCIIUsernameValidator

from .validators import validate_username


class CustomUser(AbstractUser):
    """Расширенная модель пользователя."""

    class Role(models.TextChoices):
        USER = 'user', 'Пользователь'
        MODERATOR = 'moderator', 'Модератор'
        ADMIN = 'admin', 'Администратор'

    username = models.CharField(
        max_length=150, unique=True,
        validators=(ASCIIUsernameValidator, validate_username),
        verbose_name='Имя пользователя'
    )
    email = models.EmailField(
        max_length=254, unique=True, verbose_name='E-mail'
    )
    first_name = models.CharField(
        max_length=150, blank=True, verbose_name='Имя'
    )
    last_name = models.CharField(
        max_length=150, blank=True, verbose_name='Фамилия'
    )
    bio = models.TextField(
        blank=True, verbose_name='Биография'
    )
    role = models.CharField(
        max_length=15, choices=Role, default=Role.USER,
        verbose_name='Статус пользователя'
    )

    def __str__(self):
        return self.username
