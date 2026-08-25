from django.urls import path
from . import views

app_name = "podcasts"
urlpatterns = [
    path("", views.home, name="home"), path("discover/", views.catalogue, name="catalogue"),
    path("podcasts/<str:slug>/", views.podcast_detail, name="podcast_detail"),
    path("episodes/<str:slug>/", views.episode_detail, name="episode_detail"),
    path("studio/", views.dashboard, name="dashboard"),
    path("studio/<str:model_name>/new/", views.manage_content, name="create_content"),
    path("studio/<str:model_name>/<int:pk>/edit/", views.manage_content, name="edit_content"),
    path("studio/<str:model_name>/<int:pk>/delete/", views.delete_content, name="delete_content"),
]
