from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from reviews.models import Category, Genre, Title, TitleGenre

from .serializers import (
    CategorySerializer,
    GenreSerializer,
    TitleGenreSerializer,
    TitleSerializer,
)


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
