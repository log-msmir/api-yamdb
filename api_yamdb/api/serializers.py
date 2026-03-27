from rest_framework import serializers

from reviews.models import Comments


class CommentSerializers(serializers.ModelSerializer):
    """Сериализатор для модели Comments."""

    author = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Comments
        fields = ('id', 'text', 'author', 'pub_date')
        read_only_fields = ('pub_date',)
