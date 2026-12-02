from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Book
from .validators import validate_isbn

class BookValidationTests(TestCase):
    def test_valid_isbn_13(self):
        validate_isbn("9780306406157")

    def test_invalid_isbn_rejected(self):
        with self.assertRaises(ValidationError):
            validate_isbn("9780306406158")

    def test_owner_can_open_edit_page(self):
        user = User.objects.create_user(username="owner", password="test-password-123")
        book = Book.objects.create(owner=user, title="Test Textbook", author="A. Writer",
                                   isbn="9780306406157")
        self.client.login(username="owner", password="test-password-123")
        response = self.client.get(f"/books/{book.pk}/edit/")
        self.assertEqual(response.status_code, 200)

    def test_other_user_cannot_edit_book(self):
        owner = User.objects.create_user(username="owner", password="test-password-123")
        other = User.objects.create_user(username="other", password="test-password-123")
        book = Book.objects.create(owner=owner, title="Test Textbook", author="A. Writer",
                                   isbn="9780306406157")
        self.client.login(username="other", password="test-password-123")
        response = self.client.get(f"/books/{book.pk}/edit/")
        self.assertEqual(response.status_code, 404)
