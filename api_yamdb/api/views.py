from rest_framework import viewsets
from reviews.models import Category, Genre, TitleGenre, Title
from .serializers import (
    CategorySerializer,
    TitleSerializer,
    GenreSerializer,
    TitleGenreSerializer,
)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TitleViewSet(viewsets.ModelViewSet):
    queryset = Title.objects.select_related("category")
    serializer_class = TitleSerializer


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
