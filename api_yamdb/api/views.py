from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, filters
from django.core.mail import send_mail
from django.db.models import Avg
from rest_framework import filters, viewsets, permissions
from rest_framework.pagination import PageNumberPagination
from django.conf import settings
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated

from reviews.models import Review, Comments, CustomUser, Category, Genre, Title
from .serializers import (
    UserRegistrationSerializer, CustomTokenObtainSerializer, ReviewSerializer,
    CommentSerializers, UserProfileSerializer, AdministrationUserProfiles,
    CategorySerializer, GenreSerializer, TitleReadSerializer,
    TitleWriteSerializer
)
from .permissions import (
    IsModeratorOrAdminOrReadOnly, IsAdmin, IsAdminOrReadOnly
)
from .mixins import ListCreateDestroyMixin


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
                "Ваш код подтверждения:"
                f"{serializer_data.pop('confirmation_code')}"
            ),
            from_email=settings.EMAIL_HOST_USER,  # TODO изменить на актуальный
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
    permission_classes = (IsModeratorOrAdminOrReadOnly,)

    def get_queryset(self):
        return Review.objects.filter(
            title=self.kwargs.get("title_id")
        )

    def perform_create(self, serializer):
        title_id = self.kwargs.get("title_id")
        serializer.save(author=self.request.user, title=title_id)


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с комментариями."""

    serializer_class = CommentSerializers
    permission_classes = (IsModeratorOrAdminOrReadOnly,)

    def get_review(self):
        return get_object_or_404(
            Review,
            id=self.kwargs.get("review_id"),
            title=self.kwargs.get("title_id"),
        )

    def get_queryset(self):
        return Comments.objects.filter(
            review_id=self.kwargs.get("review_id"),
            review__title=self.kwargs.get("title_id")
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
    permission_classes = (IsAdmin,)
    filter_backends = (filters.SearchFilter,)
    search_fields = ('username',)
    lookup_field = 'username'
    pagination_class = PageNumberPagination
    http_method_names = ('get', 'post', 'patch', 'delete')


class TitleViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с произведениями."""

    filter_backends = (filters.SearchFilter,)
    search_fields = ('category__slug', 'genre__slug', 'name', 'year')
    http_method_names = ('get', 'post', 'patch', 'delete')
    pagination_class = PageNumberPagination
    permission_classes = (IsAdminOrReadOnly,)

    def get_serializer_class(self):
        if self.request.method in permissions.SAFE_METHODS:
            return TitleReadSerializer
        return TitleWriteSerializer

    def get_queryset(self):
        return (
            Title.objects
            .select_related('category')
            .prefetch_related('genre')
            .annotate(rating=Avg('reviews__score'))
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)

        read_serializer = TitleReadSerializer(serializer.instance).data
        read_serializer['rating'] = 0

        return Response(read_serializer, status=status.HTTP_201_CREATED, headers=headers)


class CategoryViewSet(ListCreateDestroyMixin):
    """ViewSet для работы с категориями."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class GenreViewSet(ListCreateDestroyMixin):
    """ViewSet для работы с жанрами."""

    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
