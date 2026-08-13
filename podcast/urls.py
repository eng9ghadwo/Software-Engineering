from django.contrib.auth import views as auth_views
from django.urls import path
from . import views
from account import views as account_views
app_name = 'podcast'

urlpatterns = [
    path('', views.index, name='index'),
    path(
        'podcast/<str:podcast_id>/', views.podcast_home, name='podcast_home'
    ),  # مسار ديناميكي للبودكاست
    path('about/', views.about, name='about'),
    path(
        'episode/<int:episode_id>/',
        views.episode_detail,
        name='episode_detail',
    ),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='podcast/login.html'),
        name='login',
    ),
   

path('register/', account_views.register_view, name='register'),]