from django.urls import path, include

from .import views


users_urls_v1 = [
    path('auth/signup/', views.UserRegistrationAPIView.as_view(),
         name='registration'),
]

urlpatterns = [
    path('v1/', include(users_urls_v1))
]
