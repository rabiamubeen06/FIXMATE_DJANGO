from django.db.models.signals import post_delete
from django.dispatch import receiver

from .models import RequestImage, ReviewImage


@receiver(post_delete, sender=RequestImage)
@receiver(post_delete, sender=ReviewImage)
def delete_image_file(sender, instance, **kwargs):
    """Remove the image file when its row is deleted (also fires on cascade)."""
    if instance.image:
        instance.image.delete(save=False)