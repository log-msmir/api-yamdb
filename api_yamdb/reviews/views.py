from django.shortcuts import render
from rest_framework import viewsets

from .serializers import CommentSerializers
from  .permissions import IsAuthorOrModeratorOrAdmin
from .models import Comments


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с комментариями."""

    serializer_class = CommentSerializers
    permission_classes = (IsAuthorOrModeratorOrAdmin)

    def get_queryset(self):
        return Comments.objects.filter(review_id=self.kwargs.get('review_id'))

    def perform_create(self, serializer):
        serializer.save(
            author=self.request.user,
            review_id=self.kwargs.get('review_id')
        )
