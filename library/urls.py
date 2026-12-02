from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("books/", views.catalog, name="catalog"),
    path("books/<int:pk>/", views.book_detail, name="book-detail"),
    path("books/add/", views.book_create, name="book-create"),
    path("books/<int:pk>/edit/", views.book_update, name="book-update"),
    path("books/<int:pk>/delete/", views.book_delete, name="book-delete"),
    path("my-books/", views.my_books, name="my-books"),
    path("accounts/signup/", views.signup, name="signup"),
    path("accounts/login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
]
