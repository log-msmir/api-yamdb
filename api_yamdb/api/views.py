from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, filters
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import filters, viewsets, permissions
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from django.contrib.auth.tokens import default_token_generator


from reviews.models import Review, Comments, User, Category, Genre, Title
from .serializers import (
    UserRegistrationSerializer, TokenObtainSerializer, ReviewSerializer,
    CommentSerializers, UserProfileSerializer, AdministrationUserProfiles,
    CategorySerializer, GenreSerializer, TitleReadSerializer,
    TitleWriteSerializer
)
from .permissions import (
    IsModeratorOrAdminOrAuthorOrReadOnly, IsAdmin, IsAdminOrReadOnly
)
from .viewsets import ListCreateDestroyViewSet
from .filters import TitleFilter
from .utils import send_confirmation_code


class UserRegistrationAPIView(APIView):
    """Представление для регистрации пользователей."""

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        username = serializer.validated_data.get('username')
        email = serializer.validated_data.get('email')
        user, created = User.objects.get_or_create(
            username=username, email=email
        )
        confirmation_code = default_token_generator.make_token(user)
        send_confirmation_code(user, confirmation_code)
        return Response(serializer.data, status=status.HTTP_200_OK)


class TokenObtainPairView(APIView):
    """Представление для получения JWT токена."""

    def post(self, request):
        serializer = TokenObtainSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = get_object_or_404(
            User, username=serializer.validated_data['username']
        )
        conrirmation_code = serializer.validated_data['confirmation_code']
        if default_token_generator.check_token(user, conrirmation_code):
            user.save()
            token = RefreshToken.for_user(user)
            return {
                'token': str(token.access_token),
            }
        return Response(
            {'confirmation_code': 'Код подтверждения недействителен.'},
            status=status.HTTP_400_BAD_REQUEST
        )


class ReviewViewSet(viewsets.ModelViewSet):
    """ViewSet для управления отзывами."""

    serializer_class = ReviewSerializer
    permission_classes = (IsModeratorOrAdminOrAuthorOrReadOnly,)
    http_method_names = ('get', 'post', 'patch', 'delete')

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
    http_method_names = ('get', 'post', 'patch', 'delete')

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
            )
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
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class UserAdministrationViewSet(viewsets.ModelViewSet):
    """ViewSet для управления пользователями."""

    queryset = User.objects.all()
    serializer_class = AdministrationUserProfiles
    permission_classes = (IsAuthenticated, IsAdmin)
    filter_backends = (filters.SearchFilter,)
    search_fields = ('username',)
    lookup_field = 'username'
    pagination_class = PageNumberPagination
    http_method_names = ('get', 'post', 'patch', 'delete')


class TitleViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с произведениями."""

    filter_backends = (filters.SearchFilter, DjangoFilterBackend)
    search_fields = ('category__slug', 'genre__slug', 'name', 'year')
    filterset_class = TitleFilter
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
            .annotate(rating=(Avg('reviews_by_title__score') or 0))
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)

        read_serializer = TitleReadSerializer(serializer.instance).data

        return Response(
            read_serializer, status=status.HTTP_201_CREATED, headers=headers
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        write_serializer = self.get_serializer(
            instance,
            data=request.data,
            partial=partial
        )
        write_serializer.is_valid(raise_exception=True)
        self.perform_update(write_serializer)
        read_serializer = TitleReadSerializer(write_serializer.instance).data

        return Response(read_serializer)

    def partial_update(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)


class CategoryViewSet(ListCreateDestroyViewSet):
    """ViewSet для работы с категориями."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class GenreViewSet(ListCreateDestroyViewSet):
    """ViewSet для работы с жанрами."""

    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
