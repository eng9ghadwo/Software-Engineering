from django.db import models

class PodcastCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="نوع البودكاست")
    description = models.TextField(verbose_name="وصف النوع")
    icon = models.CharField(max_length=50, verbose_name="أيقونة التصنيف", help_text="مثلاً: tech, story, news")

    class Meta:
        verbose_name = "تصنيف البودكاست"
        verbose_name_plural = "تصنيفات البودكاست"

    def __str__(self):
        return self.name