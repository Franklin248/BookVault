from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BookForm
from .models import Book

def home(request):
    return render(request, "books/home.html", {"book_count": Book.objects.count()})

def book_list(request):
    query = request.GET.get("q", "").strip()
    books = Book.objects.all()
    if query:
        books = books.filter(Q(title__icontains=query) | Q(author__icontains=query))
    return render(request, "books/book_list.html", {"books": books, "query": query})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "books/book_detail.html", {"book": book})

def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save()
            messages.success(request, f'"{book.title}" was added to your catalog.')
            return redirect("books:list")
    else:
        form = BookForm()
    return render(request, "books/book_form.html", {"form": form, "page_title": "Add New Book", "button_text": "Add Book"})

def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            book = form.save()
            messages.success(request, f'"{book.title}" was updated.')
            return redirect("books:detail", pk=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, "books/book_form.html", {"form": form, "page_title": "Edit Book", "button_text": "Save Changes", "book": book})

def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        title = book.title
        book.delete()
        messages.success(request, f'"{title}" was deleted from your catalog.')
        return redirect("books:list")
    return render(request, "books/book_confirm_delete.html", {"book": book})
