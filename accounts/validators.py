import uuid
from pathlib import Path

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import UploadedFile

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
PROFILE_MAX_MB = 2
REQUEST_MAX_MB = 5  # also used for review images (marketplace imports this file)


def check_image(file, max_mb):
    """Validate extension and size, then rename the file to a UUID.
    Django's ImageField already verifies with Pillow that it is a real image."""
    # Existing stored file (no new upload): leave it alone
    if not isinstance(file, UploadedFile):
        return file

    ext = Path(file.name).suffix.lower().lstrip(".")
    if ext not in ALLOWED_EXTENSIONS:
        raise ValidationError("Only JPG, PNG or WEBP images are allowed.")
    if file.size > max_mb * 1024 * 1024:
        raise ValidationError(f"Image must be smaller than {max_mb} MB.")

    file.name = f"{uuid.uuid4().hex}.{ext}"  # random name, original is discarded
    return file