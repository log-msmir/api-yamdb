from rest_framework import viewsets
from django.shortcuts import get_object_or_404

from .serializers import CommentSerializers
from .permissions import IsAuthorOrModeratorOrAdmin
from reviews.models import Comments, Review


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с комментариями."""

    serializer_class = CommentSerializers
    permission_classes = (IsAuthorOrModeratorOrAdmin,)

    def get_review(self):
        review_id = self.kwargs.get('review_id')
        title_id = self.kwargs.get('title_id')
        return get_object_or_404(Review, id=review_id, title=title_id)

    def get_queryset(self):
        review_id = self.kwargs.get('review_id')
        return Comments.objects.filter(review_id=review_id)

    def perform_create(self, serializer):
        review = self.get_review()
        serializer.save(
            author=self.request.user,
            review=review
        )
