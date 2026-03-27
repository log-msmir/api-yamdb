from rest_framework.views import APIView
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from reviews.models import Category, Genre, Title, TitleGenre

from .serializers import (
    UserRegistrationSerializer,
    CategorySerializer,
    GenreSerializer,
    TitleGenreSerializer,
    TitleSerializer,
                          )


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

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TitleViewSet(viewsets.ModelViewSet):
    queryset = Title.objects.select_related("category")
    serializer_class = TitleSerializer
    filter_backends = (DjangoFilterBackend, filters.SearchFilter)
    filterset_fields = ("category", "genre")
    
    #todo get_queryset score annotate 
    #todo queryset = Title.objects.annotate( rating=Avg('reviews__score') ).all()
    #todo score integerfield round()


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class TitleGenreViewSet(viewsets.ModelViewSet):
    queryset = TitleGenre.objects.prefetch_related(
        "title",
    ).prefetch_related(
        "genre",
    )
    serializer_class = TitleGenreSerializer
