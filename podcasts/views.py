from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Count, Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoryForm, EpisodeForm, PodcastForm
from .models import Category, Episode, Podcast


def home(request):
    """يعرض المحتوى بعمليات filter وselect_related وprefetch_related وannotate وorder_by وslice وcount وexists."""
    featured = Podcast.objects.published().featured().with_relations().popular()[:3]
    latest_episodes = Episode.objects.published().with_relations().latest()[:6]
    categories = Category.objects.annotate(episode_total=Count("podcasts__episodes", filter=Q(podcasts__episodes__is_published=True), distinct=True)).order_by("name")
    return render(request, "podcasts/home.html", {"featured_podcasts": featured, "latest_episodes": latest_episodes, "categories": categories, "podcast_count": Podcast.objects.published().count(), "episode_count": Episode.objects.published().count(), "has_content": Episode.objects.published().exists()})


def catalogue(request):
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    podcasts = Podcast.objects.published().with_relations().recent()
    if query:
        podcasts = podcasts.search(query)
    if category:
        podcasts = podcasts.in_category(category)
    return render(request, "podcasts/catalogue.html", {"podcasts": podcasts, "categories": Category.objects.all(), "query": query, "selected_category": category})


def podcast_detail(request, slug):
    podcast = get_object_or_404(Podcast.objects.published().with_relations(), slug=slug)
    return render(request, "podcasts/podcast_detail.html", {"podcast": podcast, "episodes": podcast.episodes.published().with_relations().latest()})


def episode_detail(request, slug):
    episode = get_object_or_404(Episode.objects.published().with_relations(), slug=slug)
    return render(request, "podcasts/episode_detail.html", {"episode": episode})


def is_staff(user):
    return user.is_authenticated and user.is_staff


staff_required = user_passes_test(is_staff, login_url="accounts:login")


@staff_required
def dashboard(request):
    return render(request, "dashboard/home.html", {"podcast_count": Podcast.objects.count(), "episode_count": Episode.objects.count(), "category_count": Category.objects.count(), "recent_episodes": Episode.objects.with_relations().latest()[:8]})


@staff_required
def manage_content(request, model_name, pk=None):
    form_map = {"category": (Category, CategoryForm), "podcast": (Podcast, PodcastForm), "episode": (Episode, EpisodeForm)}
    if model_name not in form_map:
        raise Http404
    model, form_class = form_map[model_name]
    instance = get_object_or_404(model, pk=pk) if pk else None
    if request.method == "POST":
        form = form_class(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, "تم حفظ البيانات بنجاح.")
            return redirect("podcasts:dashboard")
    else:
        form = form_class(instance=instance)
    return render(request, "dashboard/form.html", {"form": form, "model_name": model_name, "instance": instance})


@staff_required
def delete_content(request, model_name, pk):
    model_map = {"category": Category, "podcast": Podcast, "episode": Episode}
    model = model_map.get(model_name)
    if model is None:
        raise Http404
    instance = get_object_or_404(model, pk=pk)
    if request.method == "POST":
        instance.delete()
        messages.success(request, "تم الحذف.")
        return redirect("podcasts:dashboard")
    return render(request, "dashboard/confirm_delete.html", {"instance": instance, "model_name": model_name})

