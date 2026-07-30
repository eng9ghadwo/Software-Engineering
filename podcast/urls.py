from django.urls import path
from . import views

app_name = 'podcast'

urlpatterns = [
    path('', views.index, name='index'),
    path('podcast/<str:podcast_id>/', views.podcast_home, name='podcast_home'), # مسار ديناميكي للبودكاست
    path('about/', views.about, name='about'),
    path('episode/<int:episode_id>/', views.episode_detail, name='episode_detail'),
]