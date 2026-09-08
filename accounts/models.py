from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class CustomUser(AbstractUser):
    display_name = models.CharField("الاسم الظاهر", max_length=120, blank=True)

    def __str__(self):
        return self.display_name or self.get_full_name() or self.username


class UserProfile(models.Model):
    """علاقة واحد-إلى-واحد: لكل مستخدم ملف شخصي واحد."""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile", verbose_name="المستخدم")
    bio = models.TextField("نبذة", blank=True)
    location = models.CharField("المدينة", max_length=120, blank=True)
    avatar_url = models.URLField("رابط الصورة", blank=True)
    receive_updates = models.BooleanField("تلقي تحديثات صدى", default=True)

    class Meta:
        verbose_name = "الملف الشخصي"
        verbose_name_plural = "الملفات الشخصية"

    def __str__(self):
        return f"ملف {self.user}"


@receiver(post_save, sender=CustomUser)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
    else:
        UserProfile.objects.get_or_create(user=instance)
class Notification(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
    )
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} - {self.title}"
