from django.urls import path, include
from rest_framework.routers import DefaultRouter
from reviews.views import ReviewViewSet

from .import views
from .views import (
    CategoryViewSet,
    GenreViewSet,
    TitleGenreViewSet,
    TitleViewSet,
)


router_v1 = DefaultRouter()
router_v1.register(
    r'titles/(?P<title_id>\d+)/reviews',
    ReviewViewSet,
    basename='review'
)

router_v1.register("categories", CategoryViewSet, basename="category")
router_v1.register("genres", GenreViewSet, basename="genre")
router_v1.register("titlegenres", TitleGenreViewSet, basename="genre_title")
router_v1.register("titles", TitleViewSet, basename="title")

users_urls_v1 = [
    path('auth/signup/', views.UserRegistrationAPIView.as_view(),
         name='registration'),
]

urlpatterns = [
    path('v1/', include(users_urls_v1)),
    path('v1/', include(router_v1.urls)),
]
