from rest_framework.views import APIView
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import viewsets

from reviews.models import Review
from .serializers import (
    UserRegistrationSerializer, CustomTokenObtainSerializer, ReviewSerializer
)
from .permissions import IsAuthorOrModeratorOrAdmin


class UserRegistrationAPIView(APIView):
    """Представление для регистрации пользователей."""

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer_data = serializer.save()
        send_mail(
            subject='Подтвердите регистрацию.',
            message=(
                f'Дорогой, {serializer_data['username']}\n'
                f'Ваш код подтверждения: {serializer_data.pop('code')}'
            ),
            from_email=settings.EMAIL_HOST_USER,  # TODO изменить на актуальный
            recipient_list=[serializer_data['email']],
        )
        return Response(serializer_data)


class CustomTokenObtainPairView(TokenObtainPairView):
    """Представление для получения JWT токена."""

    serializer_class = CustomTokenObtainSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    """ViewSet для управления отзывами."""

    serializer_class = ReviewSerializer
    permission_classes = IsAuthorOrModeratorOrAdmin

    def get_queryset(self):
        return Review.objects.filter(title=self.kwargs.get('title_id'))

    def perform_create(self, serializer):
        title_id = self.kwargs.get('title_id')
        serializer.save(
            author=self.request.user,
            title=title_id
        )
