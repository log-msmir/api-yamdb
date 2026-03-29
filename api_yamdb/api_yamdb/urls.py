from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from api.import_csv import import_data_from_csv


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('import-from-csv/', import_data_from_csv),
    path(
        'redoc/',
        TemplateView.as_view(template_name='redoc.html'),
        name='redoc',
    ),
]
