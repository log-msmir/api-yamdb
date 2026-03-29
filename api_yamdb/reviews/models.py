from django.db import models

from .validators import validate_year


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
        verbose_name='Год издания', validators=(validate_year,)
    )
    description = models.TextField(
        verbose_name='Описание', null=True, blank=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='titles_by_category',
        verbose_name="Категория",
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
