from django.db import models
from django.contrib.auth.models import (
    AbstractUser, BaseUserManager, UserManager
)
from django.core.validators import (
    MinValueValidator, MaxValueValidator, RegexValidator
)

from .validators import validate_username


class UserAPIManager(BaseUserManager):
    """Кастомный менеджер, без сохранения пароля."""

    def create_user(self, username, email=None, **extra_fields):
        user = self.model(username=username, email=email, **extra_fields)
        user.set_unusable_password()
        user.save()
        return user


class CustomUser(AbstractUser):
    """Расширенная модель пользователя."""

    class Role(models.TextChoices):
        USER = 'user', 'Пользователь'
        MODERATOR = 'moderator', 'Модератор'
        ADMIN = 'admin', 'Администратор'

    objects = UserManager()
    api_objects = UserAPIManager()
    username = models.CharField(
        max_length=150, unique=True,
        validators=(
            RegexValidator(
                regex=r'^[\w.@+-]+\Z',
                message='Имя пользователя содержит недопустимые символы'
            ),
            validate_username
        ),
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

    def is_admin(self) -> bool:
        return self.role == self.Role.ADMIN

    def is_moderator(self) -> bool:
        return self.role == self.Role.MODERATOR

    def is_admin_or_moderator(self) -> bool:
        return self.role in (self.Role.ADMIN, self.Role.MODERATOR)


class Review(models.Model):
    """Модель отзывов."""

    author = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='Пользователь'
    )
    title = models.IntegerField(
        verbose_name='ID произведения'
    )
    text = models.TextField(verbose_name='Текст отзыва')
    score = models.PositiveSmallIntegerField(
        verbose_name='Оценка',
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    pub_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата публикации'
    )

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        constraints = [
            models.UniqueConstraint(
                fields=['author', 'title'],
                name='unique_user_title_temp'
            )
        ]

    def __str__(self):
        return self.title[:25]


class Comments(models.Model):
    """Модель комментариев."""

    review = models.ForeignKey(
        Review,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    author = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    text = models.TextField()
    pub_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('pub_date',)
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
