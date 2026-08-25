from django.conf import settings
from django.db import models
from django.db.models import Count, Q
from django.utils import timezone
from django.utils.text import slugify


def make_unique_slug(instance, base_value):
    base_slug = slugify(base_value, allow_unicode=True) or "sada"
    slug = base_slug
    counter = 2
    while instance.__class__.objects.filter(slug=slug).exclude(pk=instance.pk).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    return slug


class Category(models.Model):
    name = models.CharField("الاسم", max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField("الوصف", blank=True)
    color = models.CharField("اللون", max_length=20, default="#A86CF6")
    icon = models.CharField("الأيقونة", max_length=40, default="موجة")

    class Meta:
        ordering = ("name",)
        verbose_name = "تصنيف"
        verbose_name_plural = "التصنيفات"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = make_unique_slug(self, self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class PodcastQuerySet(models.QuerySet):
    def published(self):
        return self.filter(is_published=True)

    def featured(self):
        return self.filter(is_featured=True)

    def with_relations(self):
        return self.select_related("host").prefetch_related("categories", "episodes")

    def search(self, term):
        return self.filter(Q(title__icontains=term) | Q(summary__icontains=term) | Q(host__display_name__icontains=term))

    def in_category(self, slug):
        return self.filter(categories__slug=slug).distinct()

    def popular(self):
        return self.annotate(episode_total=Count("episodes", distinct=True)).order_by("-episode_total", "-created_at")

    def recent(self):
        return self.order_by("-created_at")


class Podcast(models.Model):
    title = models.CharField("العنوان", max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    summary = models.CharField("الوصف المختصر", max_length=240)
    description = models.TextField("الوصف الكامل")
    host = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="hosted_podcasts", verbose_name="المقدم")
    categories = models.ManyToManyField(Category, related_name="podcasts", verbose_name="التصنيفات")
    cover_url = models.URLField("صورة الغلاف", blank=True)
    is_featured = models.BooleanField("مميز", default=False)
    is_published = models.BooleanField("منشور", default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = PodcastQuerySet.as_manager()

    class Meta:
        ordering = ("-created_at",)
        verbose_name = "بودكاست"
        verbose_name_plural = "البودكاستات"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = make_unique_slug(self, self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class EpisodeQuerySet(models.QuerySet):
    def published(self):
        return self.filter(is_published=True)

    def latest(self):
        return self.order_by("-published_at", "-created_at")

    def with_relations(self):
        return self.select_related("podcast", "podcast__host").prefetch_related("guests", "podcast__categories")

    def search(self, term):
        return self.filter(Q(title__icontains=term) | Q(description__icontains=term) | Q(podcast__title__icontains=term))


class Episode(models.Model):
    podcast = models.ForeignKey(Podcast, on_delete=models.CASCADE, related_name="episodes", verbose_name="البودكاست")
    title = models.CharField("العنوان", max_length=180)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField("الوصف")
    duration_seconds = models.PositiveIntegerField("المدة بالثواني")
    audio_url = models.URLField("رابط الصوت", blank=True)
    guests = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="guest_episodes", blank=True, verbose_name="الضيوف")
    is_published = models.BooleanField("منشورة", default=False)
    published_at = models.DateTimeField("تاريخ النشر", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = EpisodeQuerySet.as_manager()

    class Meta:
        ordering = ("-published_at", "-created_at")
        verbose_name = "حلقة"
        verbose_name_plural = "الحلقات"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = make_unique_slug(self, f"{self.podcast.title}-{self.title}")
        if self.is_published and self.published_at is None:
            self.published_at = timezone.now()
        if not self.is_published:
            self.published_at = None
        super().save(*args, **kwargs)

    @property
    def duration_label(self):
        minutes, seconds = divmod(self.duration_seconds, 60)
        return f"{minutes}:{seconds:02d}"

    def __str__(self):
        return f"{self.podcast} — {self.title}"

