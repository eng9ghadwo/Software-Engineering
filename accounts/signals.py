from django.conf import settings
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Notification


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def send_welcome_email(sender, instance, created, **kwargs):
    if created:
        if instance.email:
            send_mail(
                subject="مرحبًا بك في صدى",
                message=f"مرحبًا {instance.display_name or instance.username}،\n\n"
                        "أهلًا بك في منصة صدى للبودكاست.\n"
                        "تم إنشاء حسابك بنجاح.",
                from_email="webmaster@localhost",
                recipient_list=[instance.email],
                fail_silently=False,
            )

        Notification.objects.create(
            user=instance,
            title="مرحبًا بك في صدى",
            message="تم إنشاء حسابك بنجاح. أهلاً بك في منصة صدى للبودكاست.",
        )