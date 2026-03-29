from datetime import datetime

from typing_extensions import ReadOnly

from django.conf import settings
from django.core.cache import cache
from django.db import IntegrityError
from django.db.models import Avg
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from reviews.models import (
    Category,
    Comments,
    CustomUser,
    Genre,
    Review,
    Title,
    TitleGenre,
)

from .utils import generate_confirmation_code


class UserRegistrationSerializer(serializers.Serializer):
    """Сериализатор регистрации пользователей."""

    email = serializers.EmailField()
    username = serializers.CharField()

    def create(self, validated_data):
        username = validated_data['username']
        email = validated_data['email']
        confirmation_code = generate_confirmation_code()
        user_data = {
            'username': username,
            'email': email,
            'confirmation_code': confirmation_code,
        }
        cache.set(
            f'{username}:{confirmation_code}',
            user_data,
            timeout=settings.CONFIRMATION_CODE_LIFETIME,
        )
        return user_data


class CustomTokenObtainSerializer(serializers.Serializer):
    """Сериализатор для выдачи токенов."""

    username = serializers.CharField(required=True)
    confirmation_code = serializers.CharField(required=True, write_only=True)

    def validate(self, attrs):
        username = attrs.get('username')
        confirmation_code = attrs.get('confirmation_code')
        user_data = cache.get(f'{username}:{confirmation_code}')
        if user_data is None:
            raise serializers.ValidationError({
                'confirmation_code': (
                    'Код неактивен. Пожалуйста, запросите его повторно.'
                )
            })
        try:
            user, created = CustomUser.api_objects.get_or_create(
                username=user_data['username'], email=user_data['email']
            )
        except IntegrityError:
            raise serializers.ValidationError(
                'Пользователь с такими данными уже существует. Пожалуйста,'
                ' воспользуйте другим именем пользователя / паролем.'
            )
        finally:
            cache.delete(f'{username}:{confirmation_code}')

        token = RefreshToken.for_user(user)
        return {
            'token': str(token.access_token),
        }


class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Review."""

    author = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ('id', 'text', 'author', 'score', 'pub_date')
        read_only_fields = ('pub_date',)


class CommentSerializers(serializers.ModelSerializer):
    """Сериализатор для модели Comments."""

    author = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Comments
        fields = ('id', 'text', 'author', 'pub_date')
        read_only_fields = ('pub_date',)


class UserProfileSerializer(serializers.ModelSerializer):
    """Сериализатор данных пользователя."""

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'bio')


class AdminUserProfileSerializer(UserProfileSerializer):
    """Сериализатор управления профилями пользователей."""

    class Meta(UserProfileSerializer.Meta):
        fields = UserProfileSerializer.Meta.fields + ('role',)

    class CategorySerializer(serializers.ModelSerializer):
        """Сериализатор для модели категории."""

    class Meta:
        model = Category
        fields = (
            'id',
            'name',
            'slug',
        )


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор для модели категории."""

    class Meta:
        model = Category
        exclude = ('id',)

    def validate_name(self, value):
        if len(value) < 1:
            raise serializers.ValidationError('Поле Имя не должно быть пустым')

        return value

    def validate_slug(self, value):
        if len(value) < 1:
            raise serializers.ValidationError('Поле Slug не должно быть пустым')

        return value



class GenreSerializer(serializers.ModelSerializer):
    """Сериализатор для модели жанра."""

    class Meta:
        model = Genre
        exclude = ('id',)

    def validate_name(self, value):
        if len(value) < 1:
            raise serializers.ValidationError('Поле Имя не должно быть пустым')

        return value

    def validate_slug(self, value):
        if len(value) < 1:
            raise serializers.ValidationError('Поле Slug не должно быть пустым')

        return value


class TitleSerializer(serializers.ModelSerializer):
    """Сериализатор для произведения."""

    category = serializers.SlugRelatedField(
        queryset=Category.objects.all(),
        slug_field='name',
    )

    genre = serializers.SlugRelatedField(
        queryset=Genre.objects.all(),
        many=True,
        slug_field='name',
    )

    rating = serializers.IntegerField(read_only=True)

    class Meta:
        model = Title
        fields = (
            'id',
            'name',
            'rating',
            'year',
            'description',
            'genre',
            'category',
        )

    def validate_genre(self, value):
        if not value:
            raise serializers.ValidationError('Поле Жанр обязательное')

        return value

    def validate_name(self, value):
        if len(value) < 1:
            raise serializers.ValidationError('Поле Имя не должно быть пустым')

        return value

    def validate_year(self, value):
        if value < 1800 or value > datetime.now().year:
            raise serializers.ValidationError('Поле Год должно быть корректным')

        return value


class TitleGenreSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Название-Жанр."""

    title = TitleSerializer(read_only=True)
    genre = GenreSerializer(read_only=True, many=True)

    # title = serializers.ReadOnlyField(source='title.name')
    # genre = serializers.ReadOnlyField(source='genre.name')

    # title_name = serializers.SlugRelatedField(
    #     Title,
    #     read_only=True,
    #     many=True,
    #     # slug_field='name',
    # )

    # genre = serializers.StringRelatedField(
    #     read_only=True,
    #     many=True,
    #     # slug_field='name',
    # )

    # genre_name = serializers.SlugRelatedField(
    #     # Genre,
    #     read_only=True,
    #     many=True,
    #     slug_field='slug',
    #     # slug_field='name',
    # )

    class Meta:
        model = TitleGenre
        fields = (
            'id',
            'title',
            'genre',
            # 'genre__name',
        )
