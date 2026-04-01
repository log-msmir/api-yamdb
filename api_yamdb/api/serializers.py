from django.conf import settings
from django.shortcuts import get_object_or_404
from django.contrib.auth.validators import UnicodeUsernameValidator
from rest_framework import serializers

from reviews.models import (
    Category, Comments, User, Genre, Review, Title
)
from reviews.validators import username_not_in_reserved_names


class UserRegistrationSerializer(serializers.Serializer):
    """Сериализатор регистрации пользователей."""

    email = serializers.EmailField(
        required=True,
        max_length=settings.MAX_LENGTH_EMAIL
    )
    username = serializers.CharField(
        required=True,
        max_length=settings.MAX_LENGTH_USERNAME,
        validators=(
            username_not_in_reserved_names, UnicodeUsernameValidator()
        )
    )

    def validate(self, attrs):
        user_by_username = (
            User.objects.filter(username=attrs.get('username')).first()
        )
        user_by_email = (
            User.objects.filter(email=attrs.get('email')).first()
        )
        if user_by_username != user_by_email:
            print(user_by_username, user_by_email)
            errors = {}
            if user_by_username is not None:
                errors.update({'username': 'Имя пользователя занято.'})
            if user_by_email is not None:
                errors.update({'email': 'Данная почта уже используется.'})
            raise serializers.ValidationError(errors)
        return attrs


class TokenObtainSerializer(serializers.Serializer):
    """Сериализатор для выдачи токенов."""

    username = serializers.CharField(
        max_length=settings.MAX_LENGTH_USERNAME,
        required=True,
        validators=(
            username_not_in_reserved_names, UnicodeUsernameValidator
        )
    )
    confirmation_code = serializers.CharField(
        required=True, write_only=True
    )


class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Review."""

    author = serializers.SlugRelatedField(
        slug_field='username', read_only=True, required=False
    )

    class Meta:
        model = Review
        fields = ('id', 'text', 'author', 'score', 'pub_date')
        read_only_fields = ('pub_date',)

    def validate(self, attrs):
        request = self.context.get('request')
        if request.method == 'POST':
            view = self.context.get('view')
            if view:
                title = get_object_or_404(Title, pk=view.kwargs['title_id'])
                review = Review.objects.filter(
                    author=request.user, title=title
                )
                if review.exists():
                    raise serializers.ValidationError('Отзыв уже был оставлен')

        return attrs


class CommentSerializers(serializers.ModelSerializer):
    """Сериализатор для модели Comments."""

    author = serializers.SlugRelatedField(
        slug_field='username', read_only=True
    )

    class Meta:
        model = Comments
        fields = ('id', 'text', 'author', 'pub_date')
        read_only_fields = ('pub_date',)


class UserProfileSerializer(serializers.ModelSerializer):
    """Сериализатор данных пользователя."""

    role = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = (
            'username', 'email', 'first_name', 'last_name', 'bio', 'role'
        )


class AdministrationUserProfiles(serializers.ModelSerializer):
    """Сериализатор данных пользователей для администраторов."""

    class Meta:
        model = User
        fields = (
            'username', 'email', 'first_name', 'last_name', 'bio', 'role'
        )


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор для модели категории."""

    class Meta:
        model = Category
        fields = ('name', 'slug')


class GenreSerializer(serializers.ModelSerializer):
    """Сериализатор для модели жанра."""

    class Meta:
        model = Genre
        fields = ('name', 'slug')


class TitleReadSerializer(serializers.ModelSerializer):
    """Сериализатор для чтения произведения."""

    category = CategorySerializer()
    genre = GenreSerializer(many=True)
    rating = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Title
        fields = (
            'id', 'name', 'year', 'rating', 'description', 'genre', 'category'
        )


class TitleWriteSerializer(TitleReadSerializer):
    """Сериализатор для записи произведения."""

    category = serializers.SlugRelatedField(
        queryset=Category.objects.all(), slug_field='slug'
    )
    genre = serializers.SlugRelatedField(
        queryset=Genre.objects.all(), slug_field='slug', many=True
    )

    class Meta(TitleReadSerializer.Meta):
        pass

    def validate_genre(self, value):
        if not value:
            raise serializers.ValidationError(
                'Поле является обязательным для заполнения'
            )
        return value
