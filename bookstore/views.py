from django.shortcuts import render
from .models import Author, Book, Category

def book_list(request):
    books = Book.objects.select_related('author').prefetch_related('categories')
    return render(request, 'bookstore/book_list.html', {'books': books})

def author_list(request):
    authors = Author.objects.prefetch_related('books')
    return render(request, 'bookstore/author_list.html', {'authors': authors})

def category_list(request):
    categories = Category.objects.prefetch_related('books')
    return render(request, 'bookstore/category_list.html', {'categories': categories})
