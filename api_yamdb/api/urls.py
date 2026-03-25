from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    CategoryViewSet,
    GenreViewSet,
    GenreTitleViewSet,
    TitleViewSet,
)

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("genres", GenreViewSet, basename="genre")
router.register("genretitles", GenreTitleViewSet, basename="genre_title")
router.register("titles", TitleViewSet, basename="title")

urlpatterns = [
    path("v1/", include(router.urls)),
]
