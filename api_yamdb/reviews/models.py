from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """Модель пользователя для расширения"""

    pass


class Category(models.Model):
    """Модель категории."""

    name = models.CharField(
        "Категория",
        max_length=250,
    )
    slug = models.SlugField(
        unique=True,
        max_length=50,
    )

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self) -> str:
        return self.name


class Genre(models.Model):
    """Модель жанра."""

    name = models.CharField(
        "Жанр",
        max_length=150,
    )
    slug = models.SlugField(
        unique=True,
        max_length=50,
    )

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"

    def __str__(self) -> str:
        return self.name


class Title(models.Model):
    """Модель произведения."""

    name = models.CharField(
        "Название",
        max_length=250,
    )
    year = models.IntegerField(
        "Год издания",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="title_category",
    )

    genre = models.ManyToManyField(
        Genre,
        related_name="title_genre",
    )

    class Meta:
        verbose_name = "Произведение"
        verbose_name_plural = "Произведения"

    def __str__(self):
        return self.name


class GenreTitle(models.Model):
    genre_id = models.ForeignKey(
        Genre,
        on_delete=models.CASCADE,
    )
    title_id = models.ForeignKey(
        Title,
        on_delete=models.CASCADE,
    )

    constraints = [
        models.UniqueConstraint(
            fields=("title_id", "genre_id"),
            name="unique_title_genre",
        ),
    ]







# class Review(models.Model):
#     # user = models.ForeignKey(
#     #     CustomUser,
#     #     on_delete=models.CASCADE,
#     #     related_name="reviews",
#     #     verbose_name="Пользователь",
#     # )

#     user = models.PositiveSmallIntegerField(
#         verbose_name="Юзер",
#         # validators=[MinValueValidator(1), MaxValueValidator(10)],
#     )
#     title = models.IntegerField(verbose_name="ID произведения")
#     text = models.TextField(verbose_name="Текст отзыва")
#     score = models.PositiveSmallIntegerField(verbose_name="Оценка")
#     pub_date = models.DateTimeField(
#         auto_now_add=True,
#         verbose_name="Дата публикации",
#     )

#     class Meta:
#         verbose_name = "Отзыв"
#         verbose_name_plural = "Отзывы"
#         constraints = [
#             models.UniqueConstraint(
#                 fields=["user", "title"],
#                 name="unique_user_title_temp",
#             ),
#         ]
#         ordering = ["-pub_date"]


# TODO val
