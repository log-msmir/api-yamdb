from django.shortcuts import render
from rest_framework import viewsets

from .serializers import CommentSerializers
from  .permissions import IsAuthorOrModeratorOrAdmin


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с комментариями."""
    