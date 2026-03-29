from django.contrib import admin

from .models import Category, Genre, Title, TitleGenre, CustomUser, Review

admin.site.register(Category)
admin.site.register(Genre)


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role')
    list_display_links = ('username',)
    list_editable = ('role',)

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'title', 'score', 'pub_date')
    list_filter = ('score', 'pub_date')
    search_fields = ('author__username', 'text')

    class Meta:
        verbose_name = 'Отзыв'
        vrebose_name_plural = 'Отзывы'


class GenreInLine(admin.TabularInline):
    model = TitleGenre


@admin.register(Title)
class TitleAdmin(admin.ModelAdmin):
    inlines = (GenreInLine,)
