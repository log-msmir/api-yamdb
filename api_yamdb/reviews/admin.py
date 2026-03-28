from django.contrib import admin

from .models import CustomUser, Review, Comments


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


@admin.register(Comments)
class CommentsAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'author', 'pub_date')
    list_filter = ('pub_date',)
    search_fields = ('author__username', 'text')

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
