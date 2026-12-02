from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from .validators import validate_isbn, validate_avatar

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True,
                               validators=[validate_avatar])
    bio = models.CharField(max_length=250, blank=True)

    def __str__(self):
        return f"{self.user.username}'s profile"

class Book(models.Model):
    AVAILABLE = "available"
    RESERVED = "reserved"
    BORROWED = "borrowed"
    STATUS_CHOICES = [
        (AVAILABLE, "Available"),
        (RESERVED, "Reserved"),
        (BORROWED, "Borrowed"),
    ]

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                               related_name="books")
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    isbn = models.CharField(max_length=20, validators=[validate_isbn])
    edition = models.PositiveSmallIntegerField(
        default=1, validators=[MinValueValidator(1), MaxValueValidator(50)]
    )
    copies = models.PositiveSmallIntegerField(
        default=1, validators=[MinValueValidator(1), MaxValueValidator(100)]
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=AVAILABLE)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def clean(self):
        super().clean()
        if not self.title or not self.title.strip():
            raise ValidationError({"title": "Book title cannot be empty."})
        if not self.author or not self.author.strip():
            raise ValidationError({"author": "Author cannot be empty."})

    def __str__(self):
        return f"{self.title} by {self.author}"

class BookRequest(models.Model):
    LEND = "lend"
    SWAP = "swap"
    REQUEST_CHOICES = [(LEND, "Borrow / lend request"), (SWAP, "Swap request")]

    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="requests")
    requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    request_type = models.CharField(max_length=10, choices=REQUEST_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def clean(self):
        if not self.message or not self.message.strip():
            raise ValidationError({"message": "Please enter a message."})

    def __str__(self):
        return f"{self.requester} - {self.book}"
