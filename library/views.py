from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .forms import SignUpForm, BookForm, ProfileForm, BookRequestForm
from .models import Book

def home(request):
    featured_books = Book.objects.filter(status=Book.AVAILABLE)[:3]
    return render(request, "library/home.html", {"featured_books": featured_books})

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("catalog")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})

def catalog(request):
    book_list = Book.objects.select_related("owner").all()
    search = request.GET.get("q", "").strip()
    if search:
        book_list = book_list.filter(title__icontains=search) | book_list.filter(author__icontains=search)

    paginator = Paginator(book_list.distinct(), 6)
    page_number = request.GET.get("page")
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    return render(request, "library/catalog.html", {
        "page_obj": page_obj, "search": search
    })

def book_detail(request, pk):
    book = get_object_or_404(Book.objects.select_related("owner"), pk=pk)
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        form = BookRequestForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.book = book
            inquiry.requester = request.user
            inquiry.save()
            messages.success(request, "Your request has been sent to the book owner.")
            return redirect("book-detail", pk=book.pk)
    else:
        form = BookRequestForm()
    return render(request, "library/book_detail.html", {"book": book, "form": form})

@login_required
def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            messages.success(request, "Book listing created successfully.")
            return redirect("book-detail", pk=book.pk)
    else:
        form = BookForm()
    return render(request, "library/book_form.html", {"form": form, "heading": "Add a book"})

@login_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Book listing updated.")
            return redirect("book-detail", pk=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, "library/book_form.html", {"form": form, "heading": "Edit book"})

@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Book listing deleted.")
        return redirect("catalog")
    return render(request, "library/book_confirm_delete.html", {"book": book})

@login_required
def profile(request):
    profile_obj = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile_obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile_obj)
    return render(request, "library/profile.html", {"form": form})

@login_required
def my_books(request):
    books = Book.objects.filter(owner=request.user)
    return render(request, "library/my_books.html", {"books": books})
