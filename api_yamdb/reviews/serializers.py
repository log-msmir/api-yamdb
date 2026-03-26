from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ('id', 'text', 'author', 'score', 'pub_date')
        read_only_fields = ('pub_date',)

    def validate(self, data):
        request = self.context.get('request')

        # Только при создании проверяем уникальность
        if request and request.method == 'POST':
            user = request.user
            title_id = self.context['view'].kwargs.get('title_id')

            if user.is_authenticated and title_id:
                # Проверяем существование отзыва с таким user и title
                if Review.objects.filter(user=user, title=title_id).exists():
                    raise serializers.ValidationError(
                        'Вы уже оставили отзыв на это произведение'
                    )
        return data
