from django.contrib import admin

from .models import (
    Category, Genre, Title, TitleGenre, CustomUser, Review, Comments
)


class GenreInLine(admin.TabularInline):
    model = TitleGenre


class CommentInLine(admin.TabularInline):
    model = Comments
    readonly_fields = ('author',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    list_display_links = ('name',)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    list_display_links = ('name',)

    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'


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
    list_display = ('id', 'author', 'title', 'text', 'score', 'pub_date')
    list_display_links = ('text',)
    list_filter = ('score', 'pub_date')
    search_fields = ('author__username', 'text')
    inlines = (CommentInLine,)
    readonly_fields = ('author', 'title')

    class Meta:
        verbose_name = 'Отзыв'
        vrebose_name_plural = 'Отзывы'


@admin.register(Title)
class TitleAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'year')
    list_display_links = ('name',)
    inlines = (GenreInLine,)
    list_filter = ('year', 'genre', 'category')
