from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import CustomTokenObtainSerializer


class CustomTokenObtainPairView(TokenObtainPairView):
    """Представление для получения JWT токена."""

    serializer_class = CustomTokenObtainSerializer
