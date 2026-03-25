from django.contrib import admin

from reviews.models import Category, Genre, GenreTitle, Title

admin.site.register(Category)
admin.site.register(Genre)
admin.site.register(GenreTitle)
admin.site.register(Title)
