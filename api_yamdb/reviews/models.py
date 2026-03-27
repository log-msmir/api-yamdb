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
        through="TitleGenre",
    )

    class Meta:
        verbose_name = "Произведение"
        verbose_name_plural = "Произведения"

    def __str__(self):
        return self.name


class TitleGenre(models.Model):
    title = models.ForeignKey(
        Title,
        on_delete=models.CASCADE,
    )
    genre = models.ForeignKey(
        Genre,
        on_delete=models.CASCADE,
    )
    
    #TODO year, description
    
    # {
    #     "name": "string",
    #     "year": 0,
    #     "description": "string",
    #     "genre": [
    #     "string"
    #     ],
    #     "category": "string"
    # }

    class Meta:
        db_table = "reviews_title_genre"
        # unique_together = ["title_id", "genre_id"]

    constraints = [
        models.UniqueConstraint(
            fields=("title", "genre"),
            name="unique_title_genre",
        ),
    ]
