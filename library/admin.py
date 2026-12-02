from django.contrib import admin
from .models import Book, Profile, BookRequest

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "owner", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "author", "isbn", "owner__username")

admin.site.register(Profile)
admin.site.register(BookRequest)
