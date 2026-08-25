from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from podcasts.models import Category, Episode, Podcast


WAVE_IMAGE = "/static/podcasts/images/sada-audio-wave.jpg"
STUDIO_IMAGE = "/static/podcasts/images/sada-podcast-studio.jpg"


class Command(BaseCommand):
    help = "إضافة محتوى أولي أصلي لمنصة صدى."

    def handle(self, *args, **options):
        User = get_user_model()
        host, _ = User.objects.get_or_create(
            username="sada_host",
            defaults={"display_name": "فريق صدى", "email": "hello@sada.local", "is_staff": True},
        )
        host.set_password("SadaDemo2026!")
        host.save()

        categories = {}
        for name, description, color, icon in [
            ("تقنية", "أفكار وتجارب في العالم الرقمي.", "#A86CF6", "◈"),
            ("ثقافة", "كتب وفنون وأسئلة إنسانية مفتوحة.", "#EC8B5E", "✦"),
            ("أعمال", "قرارات عملية وبناء مسار مهني متوازن.", "#49A8A0", "⌁"),
            ("علم", "تفسير مبسّط لما يحدث حولنا.", "#5B7CFA", "◌"),
        ]:
            categories[name], _ = Category.objects.get_or_create(name=name, defaults={"description": description, "color": color, "icon": icon})

        podcasts = [
            {
                "title": "مسافة صوتية",
                "summary": "حوارات هادئة عن الأفكار التي تغيّر طريقتنا في رؤية العمل والحياة.",
                "description": "برنامج حواري من صدى يقترب من القصص المهنية والإنسانية بلغة عربية واضحة وبإيقاع هادئ.",
                "cover_url": STUDIO_IMAGE,
                "categories": ["أعمال", "ثقافة"],
                "featured": True,
                "episodes": [("كيف نبني عادة للتعلّم العميق؟", "حديث عملي عن تنظيم وقت التعلّم بعيدًا عن الضجيج، مع خطوات بسيطة قابلة للتطبيق.", 2140), ("ما الذي يجعل الفكرة قابلة للاستمرار؟", "نقاش حول الموازنة بين الحماس والخطة الصغيرة التي يمكن مواصلتها.", 1760)],
            },
            {
                "title": "نقطة ضوء",
                "summary": "علمٌ قريب من يومنا العادي، من النوم إلى المدن والذكاء الاصطناعي.",
                "description": "نستضيف في نقطة ضوء باحثين وممارسين لتبسيط الأسئلة العلمية التي تشغل حياتنا اليومية.",
                "cover_url": WAVE_IMAGE,
                "categories": ["علم", "تقنية"],
                "featured": True,
                "episodes": [("لماذا نحتاج إلى النوم فعلًا؟", "حلقة عن النوم بوصفه نظام صيانة يومي للذاكرة والقدرة على اتخاذ القرار.", 1980), ("كيف تفهم النماذج اللغوية الكلمات؟", "مدخل مبسّط إلى طريقة تعلّم الآلة من اللغة وأنماطها.", 2420)],
            },
            {
                "title": "على الهامش",
                "summary": "قراءات وأفكار ثقافية قصيرة تفتح بابًا للنقاش.",
                "description": "مساحة صوتية لربط الكتب والفنون والتجارب اليومية بأسئلة صغيرة تستحق أن نتوقف عندها.",
                "cover_url": STUDIO_IMAGE,
                "categories": ["ثقافة"],
                "featured": True,
                "episodes": [("كيف نقرأ ببطء في عالم سريع؟", "قراءة بطيئة بوصفها طريقة لاستعادة الانتباه والفضول.", 1650), ("المكان الذي نصنعه في الذاكرة", "عن علاقة المدن والروائح والأصوات بما نتذكره عن أنفسنا.", 1860)],
            },
        ]

        for podcast_data in podcasts:
            podcast, _ = Podcast.objects.get_or_create(
                title=podcast_data["title"],
                defaults={
                    "summary": podcast_data["summary"], "description": podcast_data["description"], "host": host,
                    "cover_url": podcast_data["cover_url"], "is_featured": podcast_data["featured"], "is_published": True,
                },
            )
            podcast.categories.set([categories[name] for name in podcast_data["categories"]])
            for title, description, duration in podcast_data["episodes"]:
                Episode.objects.get_or_create(
                    podcast=podcast, title=title,
                    defaults={"description": description, "duration_seconds": duration, "is_published": True},
                )

        self.stdout.write(self.style.SUCCESS("تمت إضافة محتوى صدى الأولي."))
