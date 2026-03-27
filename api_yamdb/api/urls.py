from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .import views


router_v1 = DefaultRouter()
router_v1.register(
    r'titles/(?P<title_id>\d+)/reviews',
    views.ReviewViewSet,
    basename='review'
)
router_v1.register(
    r'titles/(?P<title_id>\d+)/reviews/(?P<review_id>\d+)/comments',
    views.CommentViewSet,
    basename='comment'
)

users_urls_v1 = [
    path('auth/signup/', views.UserRegistrationAPIView.as_view(),
         name='registration'),
    path('auth/token/', views.CustomTokenObtainPairView.as_view(),
         name='token_obtain_pair'),
]

urlpatterns = [
    path('v1/', include(users_urls_v1)),
    path('v1/', include(router_v1.urls)),
]
