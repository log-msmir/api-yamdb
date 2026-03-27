from rest_framework.pagination import LimitOffsetPagination
from rest_framework.response import Response


class TitleLimitOffsetPagination(LimitOffsetPagination):
    def paginate_queryset(self, queryset, request, view=None):
        if "limit" in request.query_params or "offset" in request.query_params:
            return super().paginate_queryset(queryset, request, view)
        return None

    def get_paginated_response(self, data):
        if self.request and (
            "limit" in self.request.query_params
            or "offset" in self.request.query_params
        ):
            return Response({
                "count": self.count,
                "next": self.get_next_link(),
                "previous": self.get_previous_link(),
                "results": data,
            })
        return Response({"results": data, "pagination_type": "all_data"})
