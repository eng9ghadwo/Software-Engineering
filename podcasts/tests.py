from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .forms import EpisodeForm
from .models import Category, Episode, Podcast


class PodcastPlatformTests(TestCase):
    def setUp(self):
        self.host = get_user_model().objects.create_user(username="host", display_name="مقدم صدى", password="SafePassword123!")
        self.category = Category.objects.create(name="تقنية")
        self.podcast = Podcast.objects.create(title="بودكاست اختبار", summary="ملخص", description="وصف كامل", host=self.host, is_featured=True, is_published=True)
        self.podcast.categories.add(self.category)
        self.episode = Episode.objects.create(podcast=self.podcast, title="حلقة اختبار", description="وصف الحلقة", duration_seconds=1800, is_published=True)

    def test_many_to_many_categories(self):
        self.assertEqual(self.category.podcasts.get(), self.podcast)
        self.assertEqual(self.podcast.categories.get(), self.category)

    def test_queryset_operations(self):
        self.assertIn(self.podcast, Podcast.objects.published())
        self.assertIn(self.podcast, Podcast.objects.featured())
        self.assertIn(self.podcast, Podcast.objects.with_relations())
        self.assertIn(self.podcast, Podcast.objects.search("اختبار"))
        self.assertIn(self.podcast, Podcast.objects.in_category(self.category.slug))
        self.assertIn(self.podcast, Podcast.objects.popular())
        self.assertIn(self.podcast, Podcast.objects.recent())

    def test_episode_form_checks_minimum_duration(self):
        form = EpisodeForm(data={"podcast": self.podcast.pk, "title": "قصيرة", "description": "وصف", "duration_seconds": 10, "is_published": "on"})
        self.assertFalse(form.is_valid())
        self.assertIn("duration_seconds", form.errors)

    def test_home_page_loads(self):
        response = self.client.get(reverse("podcasts:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "بودكاست اختبار")

