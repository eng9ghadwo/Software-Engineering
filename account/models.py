from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


# تعريف المودل المخصص ليتوافق مع settings.py
class CustomUser(AbstractUser):
  pass


class UserProfile(models.Model):
  user = models.OneToOneField(
      settings.AUTH_USER_MODEL, on_delete=models.CASCADE
  )
  phone = models.CharField(max_length=20, blank=True, null=True)

  def __str__(self):
    return self.user.username