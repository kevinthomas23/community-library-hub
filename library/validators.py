import os
import re
from django.core.exceptions import ValidationError

def validate_isbn(value):
    """Validate ISBN-10 or ISBN-13, accepting spaces and hyphens."""
    cleaned = re.sub(r"[\s-]", "", value or "").upper()

    if len(cleaned) == 10:
        if not re.fullmatch(r"\d{9}[\dX]", cleaned):
            raise ValidationError("Enter a valid 10-digit ISBN.")
        total = sum((10 - i) * (10 if char == "X" else int(char))
                    for i, char in enumerate(cleaned))
        if total % 11 != 0:
            raise ValidationError("ISBN-10 checksum is invalid.")
        return

    if len(cleaned) == 13 and cleaned.isdigit():
        total = sum(int(char) * (1 if i % 2 == 0 else 3)
                    for i, char in enumerate(cleaned))
        if total % 10 != 0:
            raise ValidationError("ISBN-13 checksum is invalid.")
        return

    raise ValidationError("Enter a valid ISBN-10 or ISBN-13.")

def validate_avatar(image):
    allowed_extensions = {".jpg", ".jpeg", ".png"}
    extension = os.path.splitext(image.name)[1].lower()
    if extension not in allowed_extensions:
        raise ValidationError("Avatar must be a JPG, JPEG or PNG image.")
    if image.size > 2 * 1024 * 1024:
        raise ValidationError("Avatar file size must not exceed 2 MB.")
