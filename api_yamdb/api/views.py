from rest_framework import viewsets
from reviews.models import Category, Genre, GenreTitle, Title
from .serializers import CategorySerializer, TitleSerializer, GenreSerializer, GenreTitleSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TitleViewSet(viewsets.ModelViewSet):
    queryset = Title.objects.select_related("category_id")
    serializer_class = TitleSerializer


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class GenreTitleViewSet(viewsets.ModelViewSet):
    queryset = GenreTitle.objects.prefetch_related("title_id").prefetch_related(
        "genre_id",
    )
    serializer_class = GenreTitleSerializer
