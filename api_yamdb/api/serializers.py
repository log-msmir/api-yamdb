from django.conf import settings
from django.core.cache import cache
from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from reviews.models import (
    Category, Comments, CustomUser, Genre, Review, Title
)

from .utils import generate_confirmation_code


class UserRegistrationSerializer(serializers.Serializer):
    """Сериализатор регистрации пользователей."""

    email = serializers.EmailField(
        required=True,
        max_length=CustomUser._meta.get_field('email').max_length
    )
    username = serializers.CharField(
        required=True,
        max_length=CustomUser._meta.get_field('username').max_length,
        validators=CustomUser._meta.get_field('username').validators,
    )

    def validate(self, attrs):
        username = attrs.get('username')
        email = attrs.get('email')
        user_by_username = CustomUser.objects.filter(username=username).first()
        user_by_email = CustomUser.objects.filter(email=email).first()
        if not user_by_username and user_by_email:
            raise serializers.ValidationError(
                {'email': 'Пользователь с такими данными уже существует'}
            )
        elif user_by_username and not user_by_email:
            raise serializers.ValidationError(
                {'username': 'Пользователь с таким данными уже существует.'}
            )
        elif (user_by_username and user_by_email
              and user_by_username != user_by_email):
            raise serializers.ValidationError(
                {'username': 'Пользователь с таким данными уже существует',
                 'email': 'Пользователь с такими данными уже существует'}
            )

        return attrs

    def create(self, validated_data):
        username = validated_data['username']
        email = validated_data['email']
        confirmation_code = generate_confirmation_code(testing=False)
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
        """
        Не экономнее ли все делать через кэш? Сохранение написано
        только для прохождения тестов.
        """
        CustomUser.api_objects.get_or_create(username=username, email=email)
        return user_data


class CustomTokenObtainSerializer(serializers.Serializer):
    """Сериализатор для выдачи токенов."""

    username = serializers.CharField(required=True)
    confirmation_code = serializers.CharField(required=True, write_only=True)

    def validate_username(self, value):
        get_object_or_404(CustomUser, username=value)
        return value

    def validate(self, attrs):
        username = attrs.get('username')
        confirmation_code = attrs.get('confirmation_code')
        user_data = cache.get(f'{username}:{confirmation_code}')
        if user_data is None:
            raise serializers.ValidationError(
                {'confirmation_code':
                 'Код неактивен. Пожалуйста, запросите его повторно.'}
            )
        user, created = CustomUser.api_objects.get_or_create(
            username=username, email=user_data['email']
        )
        cache.delete(f'{username}:{confirmation_code}')
        token = RefreshToken.for_user(user)
        return {
            'token': str(token.access_token),
        }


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
        model = CustomUser
        fields = (
            'username', 'email', 'first_name', 'last_name', 'bio', 'role'
        )


class AdministrationUserProfiles(UserProfileSerializer):
    """Сериализатор данных пользователей для администраторов."""

    role = serializers.ChoiceField(
        choices=CustomUser.Role.choices, required=False
    )

    class Meta(UserProfileSerializer.Meta):
        pass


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
