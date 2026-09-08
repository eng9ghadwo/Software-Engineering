from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.contrib.auth import views as auth_views
from .forms import ProfileForm, RegisterForm

def register_view(request):
    if request.user.is_authenticated:
        return redirect("podcasts:home")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "أهلًا بك في صدى. أصبح حسابك جاهزًا.")
            return redirect("podcasts:home")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile_view(request):
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "تم حفظ بيانات ملفك الشخصي.")
            return redirect("accounts:profile")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "accounts/profile.html", {"form": form})
class CustomLoginView(auth_views.LoginView):
    template_name = "accounts/login.html"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("podcasts:home")
        return super().dispatch(request, *args, **kwargs)


@login_required
def notifications_view(request):
    notifications = request.user.notifications.all()
    return render(
        request,
        "accounts/notifications.html",
        {"notifications": notifications},
    )