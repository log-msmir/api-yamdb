<<<<<<< HEAD
from oauthlib.uri_validate import query
from rest_framework import serializers
from reviews.models import Category, Genre, TitleGenre, Title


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


class TitleSerializer(serializers.ModelSerializer):
    """Сериализатор для модели приизведения."""

    category = serializers.SlugRelatedField(
        # Category,
        slug_field="name",
        read_only=True,
    )
    
    genre = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field="name",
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


class TitleGenreSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Название-Жанр."""

    # title = TitleSerializer(read_only=True)
    # genre = GenreSerializer(read_only=True, many=True)

    title = serializers.ReadOnlyField(source="title.name")
    genre = serializers.ReadOnlyField(source="genre.name")

    # title_name = serializers.SlugRelatedField(
    #     Title,
    #     read_only=True,
    #     many=True,
    #     # slug_field="name",
    # )
    
    # genre = serializers.StringRelatedField(
    #     read_only=True,
    #     many=True,
    #     # slug_field="name",
    # )
    
    genre_name = serializers.SlugRelatedField(
        # Genre,
        read_only=True,
        many=True,
        slug_field="slug",
        # slug_field="name",
    )


    class Meta:
        model = TitleGenre
        fields = (
            "id",
            "title",
            "genre",
        )
=======
from rest_framework import serializers
from django.core.cache import cache
from django.conf import settings

from reviews.models import CustomUser
from .utils import generate_confirmation_code


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Сериализатор регистрации пользователей."""

    class Meta:
        model = CustomUser
        fields = ('email', 'username')

    def create(self, validated_data):
        username = self.validated_data['username']
        email = self.validated_data['email']
        code = generate_confirmation_code()
        user_data = {'username': username, 'email': email, 'code': code}
        cache.set(
            f'{username}:{code}', user_data,
            timeout=settings.CONFIRMATION_CODE_LIFETIME
        )
        return user_data
>>>>>>> develop
