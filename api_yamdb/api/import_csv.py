import csv

from django.http import HttpResponse, JsonResponse
from reviews.models import Category, Comments, CustomUser, Genre, Review, Title, TitleGenre

result = {'Название': 'Статус'}


def import_data_from_csv(_):
    # with open('./static/data/category.csv', encoding='utf-8') as data_file:
    #     data = csv.reader(data_file)
    #     next(data)  # Skip header row if present
    #     for data_object in data:
    #         name = data_object[1]
    #         slug = data_object[2]
    #         try:
    #             obj, created = Category.objects.get_or_create(
    #                 name=name,
    #                 slug=slug,
    #             )
    #             if created:
    #                 obj.save()
    #         except Exception as ex:
    #             msg = f'<br><br>Что-то пошло не так {name}<br>{ex}'
    #             return HttpResponse(msg)
    #         result['category'] = 'Сохранён'

    # with open('./static/data/genre.csv', encoding='utf-8') as data_file:
    #     data = csv.reader(data_file)
    #     next(data)  # Skip header row if present
    #     for data_object in data:
    #         name = data_object[1]
    #         year = data_object[2]
    #         try:
    #             obj, created = Genre.objects.get_or_create(
    #                 name=name,
    #                 slug=year,
    #             )
    #             if created:
    #                 obj.save()
    #         except Exception as ex:
    #             msg = f'<br><br>Что-то пошло не так {name}<br>{ex}'
    #             return HttpResponse(msg)
    #         result['genre'] = 'Сохранён'

    # with open('./static/data/titles.csv', encoding='utf-8') as data_file:
    #     data = csv.reader(data_file)
    #     next(data)  # Skip header row
    #     for data_object in data:
    #         name = data_object[1]
    #         year = data_object[2]
    #         category = data_object[3]
    #         try:
    #             cat = Category.objects.get(id=category)
    #             obj, created = Title.objects.get_or_create(
    #                 name=name,
    #                 year=year,
    #                 category=cat,
    #             )
    #             if created:
    #                 obj.save()
    #         except Exception as ex:
    #             msg = f'<br><br>Что-то пошло не так {name}<br>{ex}'
    #             return HttpResponse(msg)
    #         result['titles'] = 'Сохранён'

    # with open('./static/data/genre_title.csv', encoding='utf-8') as data_file:
    #     data = csv.reader(data_file)
    #     next(data)  # Skip header row
    #     for data_object in data:
    #         title_id = data_object[1]
    #         genre_id = data_object[2]
    #         # print(title_id, genre_id)
    #         try:
    #             title = Title.objects.get(id=title_id)
    #             genre = Genre.objects.get(id=genre_id)

    #             obj, created = TitleGenre.objects.get_or_create(
    #                 title=title,
    #                 genre=genre,
    #             )
    #             if created:
    #                 obj.save()
    #         except Exception as ex:
    #             msg = f'<br><br>Что-то пошло не так: genre_title<br>{ex}'
    #             return HttpResponse(msg)
    #         result['title_genre'] = 'Сохранён'


    # with open('./static/data/users.csv', encoding='utf-8') as data_file:
    #     # id,username,email,role,bio,first_name,last_name
    #     data = csv.reader(data_file)
    #     next(data)  # Skip header row
    #     for data_object in data:
    #         id = data_object[0]
    #         username = data_object[1]
    #         email = data_object[2]
    #         role = data_object[3]
    #         bio = data_object[4]
    #         first_name = data_object[5]
    #         last_name = data_object[6]
    #         # print(title_id, genre_id)
    #         try:
    #             # title = Title.objects.get(id=title_id)
    #             # genre = Genre.objects.get(id=genre_id)

    #             obj, created = CustomUser.objects.get_or_create(
    #                 pk=id,
    #                 username=username,
    #                 email=email,
    #                 role=role,
    #                 bio=bio,
    #                 first_name=first_name,
    #                 last_name=last_name,
    #             )
    #             if created:
    #                 obj.save()
    #         except Exception as ex:
    #             msg = f'<br><br>Что-то пошло не так: users<br>{ex}'
    #             return HttpResponse(msg)
    #         result['CustomUser'] = 'Сохранён'



    # with open('./static/data/review.csv', encoding='utf-8') as data_file:
    #     # id,title_id,text,author,score,pub_date
    #     data = csv.reader(data_file)
    #     next(data)  # Skip header row
    #     for data_object in data:
    #         # print(data_object)
    #         title_id = data_object[1]
    #         text = data_object[2]
    #         author = data_object[3]
    #         score = data_object[4]
    #         pub_date = data_object[5]
    #         # print(title_id, text[:10], author, score, pub_date)
    #         try:
    #             title = Title.objects.get(pk=title_id)
    #             user = CustomUser.objects.get(pk=author)
    #             print(title, user)

    #             obj, created = Review.objects.get_or_create(
    #                 title=title,
    #                 text=text,
    #                 author=user,
    #                 score=score,
    #                 pub_date=pub_date,
    #             )
    #             print(obj)
    #             if created:
    #                 obj.save()
    #         except Exception as ex:
    #             continue
    #             msg = f'<br><br>Что-то пошло не так: review<br>{ex}'
    #             return HttpResponse(msg)
    #     result['review'] = 'Сохранён'


    with open('./static/data/comments.csv', encoding='utf-8') as data_file:
        # id,review_id,text,author,pub_date
        data = csv.reader(data_file)
        next(data)  # Skip header row
        for data_object in data:
            # print(data_object)
            review_id = data_object[1]
            text = data_object[2]
            author = data_object[3]
            pub_date = data_object[4]
            print(review_id, text[:10], author, pub_date)
            try:
                review = Review.objects.get(pk=review_id)
                user = CustomUser.objects.get(pk=author)
                print(title, user)

                obj, created = Comments.objects.get_or_create(
                    review=review,
                    text=text,
                    author=user,
                    pub_date=pub_date,
                )
                print(obj)
                if created:
                    obj.save()
            except Exception as ex:
                # continue
                msg = f'<br><br>Что-то пошло не так: comments<br>{ex}'
                return HttpResponse(msg)
        result['review'] = 'Сохранён'


# id,review_id,text,author,pub_date

    return JsonResponse(result)
