from django.conf import settings
from django.core.mail import send_mail
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from rest_framework import filters, status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.views import APIView
from reviews.models import (Category, Comments, CustomUser, Genre, Review,
                            Title, TitleGenre)

from .permissions import IsAdmin, IsAdminOrReadOnly, IsAuthorOrModeratorOrAdmin
from .serializers import (AdminUserProfileSerializer, CategorySerializer,
                          CommentSerializers, CustomTokenObtainSerializer,
                          GenreSerializer, ReviewSerializer,
                          TitleGenreSerializer, TitleSerializer,
                          UserProfileSerializer, UserRegistrationSerializer)


class UserRegistrationAPIView(APIView):
    """Представление для регистрации пользователей."""

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer_data = serializer.save()
        send_mail(
            subject='Подтвердите регистрацию',
            message=(
                f'Дорогой, {serializer_data['username']}!\n\n'
                'Ваш код подтверждения:'
                f'{serializer_data.pop('confirmation_code')}'
            ),
            from_email=settings.EMAIL_HOST_USER,  # TODO изменить на актуальный
            recipient_list=[serializer_data['email']],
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
        return Review.objects.filter(title=self.kwargs.get('title_id'))

    def perform_create(self, serializer):
        title_id = self.kwargs.get('title_id')
        serializer.save(author=self.request.user, title=title_id)


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с комментариями."""

    serializer_class = CommentSerializers
    permission_classes = (IsModeratorOrAdminOrReadOnly,)

    def get_review(self):
        return get_object_or_404(
            Review,
            id=self.kwargs.get('review_id'),
            title=self.kwargs.get('title_id'),
        )

    def get_queryset(self):
        return Comments.objects.filter(review_id=self.kwargs.get('review_id'))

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
    serializer_class = AdminUserProfileSerializer
    permission_classes = (IsAdmin,)
    lookup_field = "username"


class CategoryViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с категориями."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    # pagination_class = PageNumberPagination
    permission_classes = (IsAdminOrReadOnly, )
    filter_backends = (filters.SearchFilter,)
    filterset_fields = ("name",)


class TitleViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с произведениями."""

    serializer_class = TitleSerializer
    filter_backends = (filters.SearchFilter,)
    filterset_fields = ('category__slug', 'genre__slug', 'name', 'year')
    http_method_names = ('get', 'post', 'patch', 'delete')
    pagination_class = PageNumberPagination
    permission_classes = (IsAdminOrReadOnly,)

    def get_queryset(self):
        return (
            Title.objects
            .select_related('category')
            .prefetch_related('genre')
            .annotate(rating=Avg('reviews__score'))
            .select_related('category')
            .prefetch_related('genre')
            .annotate(rating=Avg('reviews__score'))
        )


class GenreViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с жанрами."""

    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = (IsAdminOrReadOnly, )
    pagination_class = PageNumberPagination
    filter_backends = (filters.SearchFilter)
    filterset_fields = ("name",)


class TitleGenreViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с промеэуточными произведениями-жанрами."""

    queryset = TitleGenre.objects.prefetch_related(
        'title',
    ).prefetch_related(
        'genre',
    )
    serializer_class = TitleGenreSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с категориями."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    # pagination_class = MyPageNumberPagination
    permission_classes = (IsAdminOrReadOnly, )
    filter_backends = (DjangoFilterBackend, filters.SearchFilter)
    search_fields = ('name', )
    filterset_class = CategoryFilter
    lookup_field = 'slug'


class GenreViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с жанрами."""

    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = (IsAdminOrReadOnly, )
    # pagination_class = MyPageNumberPagination
    filter_backends = (DjangoFilterBackend, filters.SearchFilter)
    # filter_backends = (DjangoFilterBackend, filters.SearchFilter)
    search_fields = ('name', )
    filterset_class = GenreFilter
    lookup_field = 'slug'
    # filterset_fields = ['name'],
