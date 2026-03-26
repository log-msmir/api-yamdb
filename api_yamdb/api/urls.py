from django.urls import path

from . import views


users_urls = [
    path('v1/auth/token', views.TokenObtainPairView.as_view(),
         name='token_obtain_pair'),
]
