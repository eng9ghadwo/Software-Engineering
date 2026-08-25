from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import CustomUser, UserProfile


class RegisterForm(UserCreationForm):
    email = forms.EmailField(label="البريد الإلكتروني", required=True)

    class Meta:
        model = CustomUser
        fields = ("username", "display_name", "email", "password1", "password2")
        labels = {"username": "اسم المستخدم", "display_name": "الاسم الظاهر"}


class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ("bio", "location", "avatar_url", "receive_updates")
        widgets = {"bio": forms.Textarea(attrs={"rows": 4})}

