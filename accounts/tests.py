from django.test import TestCase

from .models import CustomUser, UserProfile


class ProfileRelationshipTests(TestCase):
    def test_user_has_one_profile(self):
        user = CustomUser.objects.create_user(username="listener", password="SafePassword123!")
        self.assertIsInstance(user.profile, UserProfile)
        self.assertEqual(UserProfile.objects.filter(user=user).count(), 1)

