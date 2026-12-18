from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.views import View
from .models import Book


class BookView(View):

    # 1. Retrieve all books
    def get(self, request, pk=None):

        if pk:
            book = get_object_or_404(Book, id=pk)

            data = {
                'id': book.id,
                'title': book.title,
                'author': book.author,
                'price': book.price,
                'published_year': book.published_year
            }

            return JsonResponse(data)

        books = Book.objects.all()

        data = []

        for book in books:
            data.append({
                'id': book.id,
                'title': book.title,
                'author': book.author,
                'price': book.price,
                'published_year': book.published_year
            })

        return JsonResponse(data, safe=False)


    # 2. Add four books
    def post(self, request):

        Book.objects.create(
            title="Python",
            author="Guido",
            price=450,
            published_year=1991
        )

        Book.objects.create(
            title="Django",
            author="Adrian",
            price=550,
            published_year=2005
        )

        Book.objects.create(
            title="Java",
            author="James Gosling",
            price=600,
            published_year=1995
        )

        Book.objects.create(
            title="C Programming",
            author="Dennis Ritchie",
            price=350,
            published_year=1978
        )

        return JsonResponse({
            'message': 'Four books added successfully'
        })


    # 3. Delete specific book
    def delete(self, request, pk):

        book = get_object_or_404(Book, id=pk)

        book.delete()

        return JsonResponse({
            'message': 'Book deleted successfully'
        })