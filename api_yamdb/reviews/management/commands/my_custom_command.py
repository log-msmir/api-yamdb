import csv

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

from reviews.models import (
    CustomUser,
    Review,
    Comments
)


class Command(BaseCommand):
    help = 'Импорт данных из CSV'

    def handle(self, *args, **options):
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
        with open(f'{path}/users.csv', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                print(row)
                CustomUser.objects.get_or_create(
                    id=row['id'],
                    defaults={
                        'username': row['username'],
                        'email': row['email'],
                        'role': row.get('role', 'user'),
                    }
                )
        self.stdout.write('✅ Users')
