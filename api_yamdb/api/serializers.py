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
