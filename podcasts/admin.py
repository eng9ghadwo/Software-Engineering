from django.contrib import admin

from .models import Category, Episode, Podcast


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "icon", "color")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}


class EpisodeInline(admin.TabularInline):
    model = Episode
    extra = 0
    fields = ("title", "duration_seconds", "is_published", "published_at")
    readonly_fields = ("published_at",)


@admin.register(Podcast)
class PodcastAdmin(admin.ModelAdmin):
    list_display = ("title", "host", "is_featured", "is_published", "created_at")
    list_filter = ("is_featured", "is_published", "categories")
    search_fields = ("title", "summary", "host__display_name")
    filter_horizontal = ("categories",)
    prepopulated_fields = {"slug": ("title",)}
    inlines = (EpisodeInline,)


@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    list_display = ("title", "podcast", "duration_seconds", "is_published", "published_at")
    list_filter = ("is_published", "podcast")
    search_fields = ("title", "description", "podcast__title")
    filter_horizontal = ("guests",)
    prepopulated_fields = {"slug": ("title",)}

