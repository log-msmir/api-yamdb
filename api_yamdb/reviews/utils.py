from django.db.models import Avg
from django.utils import timezone

from .models import Review, Title


def title_detail_queryset(id):
    queryset = (
        Title.objects
        # .select_related(
        #     "author",
        #     "category",
        #     "location",
        # )
        .annotate(score_count=Count("comments"))
        .get(pk=id)
        .order_by("-pub_date")
    )

    # if username:
    #     return queryset.filter(author__username=username)

    return queryset.filter(
        is_published=True,
        category__is_published=True,
        pub_date__date__lte=timezone.now(),
    )
