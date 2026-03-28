from rest_framework import serializers
from django.core.cache import cache
from django.conf import settings
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.cache import cache

from .utils import generate_confirmation_code
from reviews.models import CustomUser, Review, Comments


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
        confirmation_code = generate_confirmation_code(testing=True)
        user_data = {
            'username': username, 'email': email,
            'confirmation_code': confirmation_code
        }
        cache.set(
            f'{username}:{confirmation_code}', user_data,
            timeout=settings.CONFIRMATION_CODE_LIFETIME
        )
        return user_data


class CustomTokenObtainSerializer(serializers.Serializer):
    """Сериализатор для выдачи токенов."""

    username = serializers.CharField(required=True)
    confirmation_code = serializers.CharField(required=True, write_only=True)

    def _get_or_create_user(self, user_data):
        username = user_data['username']
        email = user_data['email']
        user = CustomUser.objects.filter(username=username).first()
        if user and user.email != email:
            raise serializers.ValidationError(
                'Пользователь с такими данными уже существует.'
            )
        return CustomUser.api_objects.get_or_create(
            username=username, email=email
        )

    def validate(self, attrs):
        username = attrs.get('username')
        confirmation_code = attrs.get('confirmation_code')
        user_data = cache.get(f'{username}:{confirmation_code}')
        if user_data is None:
            raise serializers.ValidationError(
                {
                    'confirmation_code': (
                        'Код неактивен. Пожалуйста, запросите его повторно.'
                    )
                }
            )
        user, created = self._get_or_create_user(user_data)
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
