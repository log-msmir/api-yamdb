from django.contrib import admin

from .models import Category, Genre, Title, TitleGenre

admin.site.register(Category)
admin.site.register(Genre)


class GenreInLine(admin.TabularInline):
    model = TitleGenre


@admin.register(Title)
class TitleAdmin(admin.ModelAdmin):
    inlines = (GenreInLine,)
