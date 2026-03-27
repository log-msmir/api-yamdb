import csv

from django.http import HttpResponse, JsonResponse
from reviews.models import Category, Genre, TitleGenre, Title

result = {"Название": "Статус"}


def import_data_from_csv(_):
    # with open("./static/data/category.csv", encoding="utf-8") as data_file:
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
    #             msg = f"<br><br>Что-то пошло не так {name}<br>{ex}"
    #             return HttpResponse(msg)
    #         result["category"] = "Сохранён"

    # with open("./static/data/genre.csv", encoding="utf-8") as data_file:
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
    #             msg = f"<br><br>Что-то пошло не так {name}<br>{ex}"
    #             return HttpResponse(msg)
    #         result["genre"] = "Сохранён"

    # with open("./static/data/titles.csv", encoding="utf-8") as data_file:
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
    #             msg = f"<br><br>Что-то пошло не так {name}<br>{ex}"
    #             return HttpResponse(msg)
    #         result["titles"] = "Сохранён"

    with open("./static/data/genre_title.csv", encoding="utf-8") as data_file:
        data = csv.reader(data_file)
        next(data)  # Skip header row
        for data_object in data:
            title_id = data_object[1]
            genre_id = data_object[2]
            # print(title_id, genre_id)
            try:
                title = Title.objects.get(id=title_id)
                genre = Genre.objects.get(id=genre_id)

                obj, created = TitleGenre.objects.get_or_create(
                    title=title,
                    genre=genre,
                )
                if created:
                    obj.save()
            except Exception as ex:
                msg = f"<br><br>Что-то пошло не так: genre_title<br>{ex}"
                return HttpResponse(msg)
            result["title_genre"] = "Сохранён"

    return JsonResponse(result)
