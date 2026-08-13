from datetime import datetime
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from .models import PodcastItem
from django.contrib.auth.decorators import login_required
# قائمة تحتوي على كافة بيانات البودكاستات المتاحة
PODCASTS_DATA = {
    'Fnjan-Tech': {
        'podcast_name': 'فنجان | Fnjan Podcast',
        'host_name': 'عبدالرحمن أبومالح',
        'bio': 'يناقش قضايا اجتماعية، ثقافية، وفكرية عبر استضافة شخصيات بارزة في حوارات عميقة.',
        'launch_date': datetime(2018, 3, 15),
        'listeners_count': 150000,
        'categories': ['ثقافة', 'فكر', 'مجتمع'],
        'cover_image': 'podcast/images/avatar.jpg',
        'episodes': [
            {
                'id': 1,
                'title': 'كيف تدار الشركات الناشئة؟',
                'duration': 75,
                'is_published': True,
            },
            {
                'id': 2,
                'title': 'مستقبل التعليم في الوطن العربي',
                'duration': 60,
                'is_published': True,
            },
            {
                'id': 3,
                'title': 'حوار حول صناعة المحتوى',
                'duration': 90,
                'is_published': False,
            },
        ],
    },
    'Sci-Talk': {
        'podcast_name': 'عالم بسيط وعلوم سهلة (الدحيح)',
        'host_name': 'أحمد الغندور (الدحيح)',
        'bio': 'تبسيط العلوم والمعلومات التاريخية والكونية بأسلوب تشويقي وسهل للجميع.',
        'launch_date': datetime(2019, 10, 1),
        'listeners_count': 250000,
        'categories': ['علوم', 'تاريخ', 'تكنولوجيا'],
        'cover_image': 'podcast/images/kj.jpg',
        'episodes': [
            {
                'id': 1,
                'title': 'سر نظريات النسبية لـ أينشتاين',
                'duration': 25,
                'is_published': True,
            },
            {
                'id': 2,
                'title': 'كيف نشأت المجرات؟',
                'duration': 20,
                'is_published': True,
            },
            {
                'id': 3,
                'title': 'الذكاء الاصطناعي والمستقبل',
                'duration': 30,
                'is_published': True,
            },
        ],
    },
    'Warm-Echoes': {
        'podcast_name': 'أبجورة | خطوات الوعي',
        'host_name': 'لبنى الخميس',
        'bio': 'يطرح قصصاً وأفكاراً من الأدب، الفلسفة، والتاريخ بأسلوب سردي ممتع وملهم.',
        'launch_date': datetime(2020, 1, 10),
        'listeners_count': 90000,
        'categories': ['أدب', 'فلسفة', 'تطوير ذات'],
        'cover_image': 'podcast/images/sss.jpg',
        'episodes': [
            {
                'id': 1,
                'title': 'عن فن البدايات الجديدة',
                'duration': 18,
                'is_published': True,
            },
            {
                'id': 2,
                'title': 'رحلة البحث عن الطمأنينة',
                'duration': 22,
                'is_published': True,
            },
            {
                'id': 3,
                'title': 'قصص من الذاكرة والأدب',
                'duration': 20,
                'is_published': False,
            },
        ],
    },
}


# 1. الصفحة الرئيسية (تجلب البيانات مباشرة من لوحة التحكم وقاعدة البيانات)
def index(request):
  podcasts = PodcastItem.objects.all()
  return render(request, 'podcast/index.html', {'podcasts': podcasts})


# 2. صفحة عرض البودكاست المحدد (تعرض التفاصيل بحسب البودكاست المختَار)
def podcast_home(request, podcast_id='Fnjan-Tech'):
  context = PODCASTS_DATA.get(podcast_id, PODCASTS_DATA['Fnjan-Tech'])
  return render(request, 'podcast/home.html', context)


# 3. صفحة تفاصيل الحلقة
def episode_detail(request, episode_id):
  return render(request, 'podcast/detail.html', {'episode_id': episode_id})


# 4. صفحة عن المنصة
def about(request):
  return render(request, 'podcast/about.html')


# 5. صفحة تسجيل حساب جديد
#def register_view(request):
 # if request.method == 'POST':
  #  form = UserCreationForm(request.POST)
   # if form.is_valid():
    #  form.save()
     # return redirect('login')
  #else:
   # form = UserCreationForm()
  #return render(request, 'podcast/register.html', {'form': form})