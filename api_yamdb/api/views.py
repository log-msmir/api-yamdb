from rest_framework import viewsets
from reviews.models import Category, Genre, GenreTitle, Title


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()


class TitleViewSet(viewsets.ModelViewSet):
    queryset = Title.objects.all().select_related("category")


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()


class GenreTitleViewSet(viewsets.ModelViewSet):
    queryset = GenreTitle.objects.prefetch_related("title").prefetch_related(
        "genre",
    )
