from django.conf import settings
from django.db import models


class UserProfile(models.Model):
  user = models.OneToOneField(
      settings.AUTH_USER_MODEL,
      on_delete=models.CASCADE,
      related_name='podcast_user_profile',
  )
  phone = models.CharField(max_length=20, blank=True, null=True)

  def __str__(self):
    return self.user.username

class PodcastItem(models.Model):
  title = models.CharField(max_length=200, verbose_name='عنوان البودكاست')
  host_name = models.CharField(max_length=100, verbose_name='اسم المقدم')
  description = models.TextField(verbose_name='الوصف')
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.title
  