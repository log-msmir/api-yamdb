from django.conf import settings
from django.core.mail import send_mail
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, filters
from rest_framework import viewsets, permissions
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from reviews.models import Review, Comments, CustomUser, Category, Genre, Title
from .serializers import (
    UserRegistrationSerializer,
    CustomTokenObtainSerializer,
    ReviewSerializer,
    CommentSerializers,
    UserProfileSerializer,
    AdministrationUserProfiles,
    CategorySerializer,
    GenreSerializer,
    TitleReadSerializer,
    TitleWriteSerializer,
)
from .permissions import (
    IsModeratorOrAdminOrAuthorOrReadOnly,
    IsAdmin,
    IsAdminOrReadOnly,
)
from .mixins import ListCreateDestroyMixin
from .filters import TitleFilter


class UserRegistrationAPIView(APIView):
    """Представление для регистрации пользователей."""

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer_data = serializer.save()
        send_mail(
            subject="Подтвердите регистрацию",
            message=(
                f"Дорогой, {serializer_data['username']}!\n\n"
                "Ваш код подтверждения: "
                f"{serializer_data.pop('confirmation_code')}"
            ),
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[serializer_data["email"]],
        )
        return Response(serializer_data)


class CustomTokenObtainPairView(APIView):
    """Представление для получения JWT токена."""

    def post(self, request):
        serializer = CustomTokenObtainSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(
            serializer.validated_data,
            status=status.HTTP_200_OK,
        )


class ReviewViewSet(viewsets.ModelViewSet):
    """ViewSet для управления отзывами."""

    serializer_class = ReviewSerializer
    permission_classes = (IsModeratorOrAdminOrAuthorOrReadOnly,)
    http_method_names = settings.ADMIN_METHODS

    def get_title(self):
        return get_object_or_404(Title, pk=self.kwargs.get('title_id'))

    def get_queryset(self):
        return Review.objects.filter(title=self.get_title())

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, title=self.get_title())


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с комментариями."""

    serializer_class = CommentSerializers
    permission_classes = (IsModeratorOrAdminOrAuthorOrReadOnly,)
    http_method_names = settings.ADMIN_METHODS

    def get_review(self):
        return get_object_or_404(
            Review,
            pk=self.kwargs.get('review_id'),
            title=self.kwargs.get('title_id'),
        )

    def get_queryset(self):
        return Comments.objects.filter(
            review=self.get_review(),
            review__title=get_object_or_404(
                Title, pk=self.kwargs.get('title_id')
            ),
        )

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, review=self.get_review())


class UserProfileAPIView(APIView):
    """Получение и редактирования данных профиля пользователя."""

    permission_classes = (IsAuthenticated,)

    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request):
        serializer = UserProfileSerializer(
            request.user, data=request.data, partial=True
        )
        if serializer.is_valid(raise_exception=True):
            serializer.save()
        return Response(serializer.data)


class UserAdministrationViewSet(viewsets.ModelViewSet):
    """ViewSet для управления пользователями."""

    queryset = CustomUser.objects.all()
    serializer_class = AdministrationUserProfiles
    permission_classes = (IsAuthenticated, IsAdmin)
    filter_backends = (filters.SearchFilter,)
    search_fields = ('username',)
    lookup_field = 'username'
    pagination_class = PageNumberPagination
    http_method_names = settings.ADMIN_METHODS


class TitleViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с произведениями."""

    filter_backends = (filters.SearchFilter, DjangoFilterBackend)
    search_fields = ('category__slug', 'genre__slug', 'name', 'year')
    filterset_class = TitleFilter
    http_method_names = settings.ADMIN_METHODS
    pagination_class = PageNumberPagination
    permission_classes = (IsAdminOrReadOnly,)

    def get_serializer_class(self):
        if self.request.method in permissions.SAFE_METHODS:
            return TitleReadSerializer
        return TitleWriteSerializer

    def get_queryset(self):
        return (
            Title.objects.select_related('category')
            .prefetch_related('genre')
            .annotate(rating=(Avg('reviews_by_title__score')))
            .annotate(rating=Avg('reviews_by_title__score'))
        )


class CategoryViewSet(ListCreateDestroyMixin):
    """ViewSet для работы с категориями."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class GenreViewSet(ListCreateDestroyMixin):
    """ViewSet для работы с жанрами."""

    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
