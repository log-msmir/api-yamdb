from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from reviews.models import Review, Comments, CustomUser
from .serializers import (
    UserRegistrationSerializer, CustomTokenObtainSerializer, ReviewSerializer,
    CommentSerializers, UserProfileSerializer, AdminUserProfileSerializer,
    CategorySerializer,
    GenreSerializer,
    TitleGenreSerializer,
    TitleSerializer,
)
from .permissions import IsAuthorOrModeratorOrAdmin, IsAdmin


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
            serializer.validated_data, status=status.HTTP_200_OK
        )


class ReviewViewSet(viewsets.ModelViewSet):
    """ViewSet для управления отзывами."""

    serializer_class = ReviewSerializer
    permission_classes = (IsAuthorOrModeratorOrAdmin,)

    def get_queryset(self):
        return Review.objects.filter(title=self.kwargs.get('title_id'))

    def perform_create(self, serializer):
        title_id = self.kwargs.get('title_id')
        serializer.save(
            author=self.request.user,
            title=title_id
        )


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с комментариями."""

    serializer_class = CommentSerializers
    permission_classes = (IsAuthorOrModeratorOrAdmin,)

    def get_review(self):
        return get_object_or_404(
            Review,
            id=self.kwargs.get('review_id'),
            title=self.kwargs.get('title_id')
        )

    def get_queryset(self):
        return Comments.objects.filter(review_id=self.kwargs.get('review_id'))

    def perform_create(self, serializer):
        serializer.save(
            author=self.request.user,
            review=self.get_review()
        )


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
    lookup_field = 'username'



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