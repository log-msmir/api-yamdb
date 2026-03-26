from rest_framework import serializers

from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Review.
    Обеспечивает преобразование данных отзыва в JSON и обратно.
    Поле author выводится в виде строкового представления (username)
    и доступно только для чтения. Поле pub_date автоматически
    устанавливается при создании и не может быть изменено.
    """
    author = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ('id', 'text', 'author', 'score', 'pub_date')
        read_only_fields = ('pub_date',)
