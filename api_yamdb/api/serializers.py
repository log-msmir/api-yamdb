from rest_framework import serializers
from reviews.models import Category, Genre, GenreTitle, Title


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор для модели категории."""

    class Meta:
        model = Category
        fields = (
            "id",
            "name",
            "slug",
        )


class GenreSerializer(serializers.ModelSerializer):
    """Сериализатор для модели жанра."""

    class Meta:
        model = Genre
        fields = (
            "id",
            "name",
            "slug",
        )


class GenreTitleSerializer(serializers.ModelSerializer):
    """Сериализатор для модели жанра."""

    class Meta:
        model = GenreTitle
        fields = (
            "id",
            "title_id",
            "genre_id",
        )


class TitleSerializer(serializers.ModelSerializer):
    """Сериализатор для модели приизведения."""

    category = serializers.SlugRelatedField(
        slug_field="name",
        many=False,
        read_only=True,
    )
    genre = serializers.SlugRelatedField(
        slug_field="name",
        many=True,
        read_only=True,
    )
    class Meta:
        model = Title
        fields = (
            "id",
            "name",
            "year",
            "category",
            "genre",
        )
