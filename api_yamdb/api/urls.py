from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views
from .views import (
    CategoryViewSet,
    CommentViewSet,
    GenreViewSet,
    ReviewViewSet,
    TitleGenreViewSet,
    TitleViewSet,
    UserAdministrationViewSet,
)

router_v1 = DefaultRouter()
router_v1.register(
    r"titles/(?P<title_id>\d+)/reviews", ReviewViewSet, basename="review",
)
router_v1.register(
    r"titles/(?P<title_id>\d+)/reviews/(?P<review_id>\d+)/comments",
    CommentViewSet,
    basename="comment",
)
router_v1.register("users", UserAdministrationViewSet, basename="users")

router_v1.register("categories", CategoryViewSet, basename="category")
router_v1.register("genres", GenreViewSet, basename="genre")
router_v1.register("titlegenres", TitleGenreViewSet, basename="title_genre")
router_v1.register("titles", TitleViewSet, basename="title")

users_urls_v1 = [
    path(
        "auth/signup/",
        views.UserRegistrationAPIView.as_view(),
        name="registration",
    ),
    path(
        "auth/token/",
        views.CustomTokenObtainPairView.as_view(),
        name="token_obtain_pair",
    ),
    path("users/me/", views.UserProfileAPIView.as_view(), name="user_profile"),
]

urlpatterns = [
    path("v1/", include(users_urls_v1)),
    path("v1/", include(router_v1.urls)),
]
