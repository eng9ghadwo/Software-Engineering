from django import forms

from .models import Category, Episode, Podcast


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ("name", "description", "color", "icon")
        widgets = {"description": forms.Textarea(attrs={"rows": 3}), "color": forms.TextInput(attrs={"type": "color"})}


class PodcastForm(forms.ModelForm):
    class Meta:
        model = Podcast
        fields = ("title", "summary", "description", "host", "categories", "cover_url", "is_featured", "is_published")
        widgets = {"description": forms.Textarea(attrs={"rows": 5}), "categories": forms.CheckboxSelectMultiple()}


class EpisodeForm(forms.ModelForm):
    class Meta:
        model = Episode
        fields = ("podcast", "title", "description", "duration_seconds", "audio_url", "guests", "is_published")
        widgets = {"description": forms.Textarea(attrs={"rows": 5}), "guests": forms.CheckboxSelectMultiple()}

    def clean_duration_seconds(self):
        duration = self.cleaned_data["duration_seconds"]
        if duration < 30:
            raise forms.ValidationError("يجب ألا تقل مدة الحلقة عن 30 ثانية.")
        return duration

