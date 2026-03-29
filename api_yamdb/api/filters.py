import django_filters as filters

from reviews.models import Category, Genre


class CategoryFilter(filters.FilterSet):
    """Фильтр для жанров."""

    name = filters.CharFilter(field_name='name', lookup_expr='icontains')

    genre = filters.ModelMultipleChoiceFilter(
        queryset=Category.objects.all(),
        field_name='name',
        to_field_name='name',
    )


class GenreFilter(filters.FilterSet):
    """Фильтр для жанров."""

    name = filters.CharFilter(field_name='name', lookup_expr='icontains')

    genre = filters.ModelMultipleChoiceFilter(
        queryset=Genre.objects.all(),
        field_name='name',
    )
