import csv

from django.core.management.base import BaseCommand

from reviews.models import (
    CustomUser,
    Review,
    Comments,
    Title,
    Category,
    Genre,
    TitleGenre
)


class Command(BaseCommand):
    """Команда для импорта данных из CSV файлов в базу данных."""

    help = 'Импорт данных из CSV'

    def handle(self, *args, **options):
        """
        Основной метод команды.
        Определяет путь к CSV файлам и последовательно вызывает методы импорта.
        """

        path = 'static/data'

        self.import_users(path)
        self.import_categories(path)
        self.import_genres(path)
        self.import_titles(path)
        self.import_genre_title(path)
        self.import_reviews(path)
        self.import_comments(path)

        self.stdout.write(self.style.SUCCESS('Готово!'))

    def import_users(self, path):
        """Импорт пользователей из users.csv."""

        with open(f'{path}/users.csv', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                CustomUser.objects.get_or_create(
                    id=row['id'],
                    defaults={
                        'username': row['username'],
                        'email': row['email'],
                        'role': row.get('role', 'user'),
                    }
                )
        self.stdout.write('✅ Users')

    def import_categories(self, path):
        """Импорт категорий из category.csv."""

        with open(f'{path}/category.csv', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                Category.objects.get_or_create(
                    id=row['id'],
                    defaults={'name': row['name'], 'slug': row['slug']}
                )
        self.stdout.write('✅ Categories')

    def import_genres(self, path):
        """Импорт жанров из genre.csv."""

        with open(f'{path}/genre.csv', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                Genre.objects.get_or_create(
                    id=row['id'],
                    defaults={'name': row['name'], 'slug': row['slug']}
                )
        self.stdout.write('✅ Genres')

    def import_titles(self, path):
        """Импорт произведений из titles.csv."""

        with open(f'{path}/titles.csv', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                category = Category.objects.get(
                    id=row['category']) if row.get('category') else None
                Title.objects.get_or_create(
                    id=row['id'],
                    defaults={
                        'name': row['name'],
                        'year': row['year'],
                        'description': row.get('description', ''),
                        'category': category
                    }
                )
        self.stdout.write('✅ Titles')

    def import_genre_title(self, path):
        """Импорт связей произведений с жанрами из genre_title.csv."""

        with open(f'{path}/genre_title.csv', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                title = Title.objects.get(id=row['title_id'])
                genre = Genre.objects.get(id=row['genre_id'])
                TitleGenre.objects.get_or_create(title=title, genre=genre)
        self.stdout.write('✅ Title-Genre')

    def import_reviews(self, path):
        """Импорт отзывов из review.csv."""

        with open(f'{path}/review.csv', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                Review.objects.get_or_create(
                    id=row['id'],
                    defaults={
                        'author_id': row['author'],
                        'title_id': row['title_id'],
                        'text': row['text'],
                        'score': row['score'],
                        'pub_date': row['pub_date']
                    }
                )
        self.stdout.write('✅ Reviews')

    def import_comments(self, path):
        """Импорт комментариев из comments.csv."""

        with open(f'{path}/comments.csv', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                Comments.objects.get_or_create(
                    id=row['id'],
                    defaults={
                        'review_id': row['review_id'],
                        'author_id': row['author'],
                        'text': row['text'],
                        'pub_date': row['pub_date']
                    }
                )
        self.stdout.write('✅ Comments')
