from django.db.models.signals import post_delete
from django.dispatch import receiver

from .models import User


@receiver(post_delete, sender=User)
def delete_profile_picture(sender, instance, **kwargs):
    """When a user row is deleted, remove the picture file from disk too."""
    if instance.profile_picture:
        instance.profile_picture.delete(save=False)  # save=False: the row is already gone