from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.conf import settings

from .validators import username_not_in_reserved_names, year_not_in_the_future


class User(AbstractUser):
    """Расширенная модель пользователя."""

    class Role(models.TextChoices):
        USER = 'user', 'Пользователь'
        MODERATOR = 'moderator', 'Модератор'
        ADMIN = 'admin', 'Администратор'

    username = models.CharField(
        max_length=settings.MAX_LENGTH_USERNAME, unique=True,
        validators=(
            UnicodeUsernameValidator(), username_not_in_reserved_names
        ),
        verbose_name='Имя пользователя'
    )
    email = models.EmailField(
        unique=True, verbose_name='E-mail'
    )
    first_name = models.CharField(
        max_length=settings.MAX_LENGTH_FIRST_NAME, blank=True,
        verbose_name='Имя'
    )
    last_name = models.CharField(
        max_length=settings.MAX_LENGTH_LAST_NAME, blank=True,
        verbose_name='Фамилия'
    )
    bio = models.TextField(blank=True, verbose_name='Биография')
    role = models.CharField(
        choices=Role,
        default=Role.USER,
        verbose_name='Статус пользователя',
    )

    def __str__(self):
        return self.username

    def is_admin(self) -> bool:
        return self.role == self.Role.ADMIN or self.is_superuser

    def is_moderator(self) -> bool:
        return self.role == self.Role.MODERATOR


class Review(models.Model):
    """Модель отзывов."""

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reviews_by_author',
        verbose_name='Пользователь',
    )
    title = models.ForeignKey(
        'Title',
        verbose_name='Произведение',
        related_name='reviews_by_title',
        on_delete=models.CASCADE,
    )

    text = models.TextField(verbose_name='Текст отзыва')
    score = models.PositiveSmallIntegerField(
        verbose_name='Оценка',
        validators=[MinValueValidator(1), MaxValueValidator(10)],
    )
    pub_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата публикации',
    )

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        constraints = [
            models.UniqueConstraint(
                fields=['author', 'title'], name='unique_user_title_temp'
            )
        ]

    def __str__(self):
        return self.text[:25]


class Comments(models.Model):
    """Модель комментариев."""

    review = models.ForeignKey(
        Review, on_delete=models.CASCADE, related_name='comments',
        verbose_name='Отзыв'
    )
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='comments',
        verbose_name='Автор'
    )
    text = models.TextField(verbose_name='Текст')
    pub_date = models.DateTimeField(
        auto_now_add=True, verbose_name='Дата публикации')

    class Meta:
        ordering = ('pub_date',)
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return f'№ {self.pk}. Комментарий - {self.author}'


class Category(models.Model):
    """Модель категории."""

    name = models.CharField(
        verbose_name='Категория', max_length=256
    )
    slug = models.SlugField(
        verbose_name='Слаг', unique=True, max_length=50
    )

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class Genre(models.Model):
    """Модель жанра."""

    name = models.CharField(
        verbose_name='Жанр', max_length=256
    )
    slug = models.SlugField(
        verbose_name='Слаг', unique=True, max_length=50
    )

    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'

    def __str__(self):
        return self.name


class Title(models.Model):
    """Модель произведения."""

    name = models.CharField(
        verbose_name='Название', max_length=256
    )
    year = models.PositiveIntegerField(
        verbose_name='Год издания', validators=(year_not_in_the_future,)
    )
    description = models.TextField(
        verbose_name='Описание', blank=True, default=''
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='titles_by_category',
        verbose_name='Категория',
    )

    genre = models.ManyToManyField(
        Genre,
        related_name='titles_by_genre',
        through='TitleGenre',
        verbose_name='Жанры',
    )

    class Meta:
        verbose_name = 'Произведение'
        verbose_name_plural = 'Произведения'
        constraints = (
            models.UniqueConstraint(
                fields=('name', 'year'), name='title_name_year'
            ),
        )

    def __str__(self):
        return self.name


class TitleGenre(models.Model):
    """Промежуточная таблица m2m: title & genre."""
    title = models.ForeignKey(
        Title, on_delete=models.CASCADE, verbose_name='Произведение'
    )
    genre = models.ForeignKey(
        Genre, on_delete=models.CASCADE, verbose_name='Жанр'
    )

    constraints = [
        models.UniqueConstraint(
            fields=('title', 'genre'),
            name='unique_title_genre',
        ),
    ]

    def __str__(self):
        return ''
