from django.contrib import admin

from reviews.models import Category, Genre, TitleGenre, Title

admin.site.register(Category)
admin.site.register(Genre)
admin.site.register(TitleGenre)
admin.site.register(Title)
