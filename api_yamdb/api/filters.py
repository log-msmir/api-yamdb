import django_filters
from django_filters import rest_framework
from reviews.models import Title


class TitleFilter(rest_framework.FilterSet):
    """Кастомный фильтр для произведений."""

    category = django_filters.CharFilter(
        field_name='category__slug',
        lookup_expr='icontains',
    )
    genre = django_filters.CharFilter(
        field_name='genre__slug',
        lookup_expr='icontains',
    )
    name = django_filters.CharFilter(
        field_name='name',
        lookup_expr='icontains',
    )
    year = django_filters.NumberFilter(
        field_name='year',
        lookup_expr='exact',
    )

    class Meta:
        model = Title
        fields = ('category', 'genre', 'name', 'year')
