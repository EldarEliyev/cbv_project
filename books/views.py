from django.views.generic import ListView, DetailView, CreateView
from.models import Book


class BookListView(ListView):
    model = Book 
    template_name = "book_list.html"
    context_object_name = "books"


class BookDetailView(DetailView):
    model = Book 
    template_name = "book_detail.html"


class BookCreateView(CreateView):
    model = Book 
    fields = ["title",  "author",  "description"]
    template_name = "book_form.html"

