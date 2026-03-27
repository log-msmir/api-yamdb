<<<<<<< HEAD
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    CategoryViewSet,
    GenreViewSet,
    TitleGenreViewSet,
    TitleViewSet,
)

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("genres", GenreViewSet, basename="genre")
router.register("titlegenres", TitleGenreViewSet, basename="genre_title")
router.register("titles", TitleViewSet, basename="title")

urlpatterns = [
    path("v1/", include(router.urls)),
=======
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from reviews.views import ReviewViewSet

from .import views


router_v1 = DefaultRouter()
router_v1.register(
    r'titles/(?P<title_id>\d+)/reviews',
    ReviewViewSet,
    basename='review'
)

users_urls_v1 = [
    path('auth/signup/', views.UserRegistrationAPIView.as_view(),
         name='registration'),
]

urlpatterns = [
    path('v1/', include(users_urls_v1)),
    path('v1/', include(router_v1.urls)),
>>>>>>> develop
]
