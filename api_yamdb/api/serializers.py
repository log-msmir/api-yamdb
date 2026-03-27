from rest_framework import serializers
from django.core.cache import cache
from django.conf import settings
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.core.cache import cache

from .utils import generate_confirmation_code
from reviews.models import CustomUser, Review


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


class CustomTokenObtainSerializer(TokenObtainPairSerializer):
    """Сериализатор для выдачи токенов."""

    username_field = 'username'
    confirmation_code = serializers.CharField(required=True, write_only=True)

    def validate(self, attrs):
        username = attrs.get('username')
        confirmation_code = attrs.get('confirmation_code')
        user_data = cache.get(f'{username}:{confirmation_code}')
        if user_data is None:
            raise serializers.ValidationError(
                'Временный неактивен. Пожалуйста, запросите его повторно.'
            )
        user = CustomUser.objects.create_user(
            username=user_data['username'], email=user_data['email']
        )
        refresh = self.get_token(user)

        return {
            'token': str(refresh.access_token),
        }

    class Meta:
        model = CustomUser
        fields = ('username', 'code')


class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Review."""

    author = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ('id', 'text', 'author', 'score', 'pub_date')
        read_only_fields = ('pub_date',)
