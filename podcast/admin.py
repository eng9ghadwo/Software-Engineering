
from django.contrib import admin
from .models import PodcastItem, UserProfile

admin.site.register(UserProfile)
admin.site.register(PodcastItem)
