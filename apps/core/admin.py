from django.contrib import admin
from django import forms
from ckeditor.widgets import CKEditorWidget

from .models import AboutPage, HomePage, SiteSettings


class AboutPageAdminForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorWidget(), required=False)

    class Meta:
        model = AboutPage
        fields = '__all__'


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    form = AboutPageAdminForm
    list_display = ('title', 'updated_at')
    fields = ('title', 'subtitle', 'content', 'profile_image', 'cv_file', 'learn_more_url')


@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    list_display = ('hero_title', 'updated_at')
    fields = (
        'hero_title',
        'hero_subtitle',
        'hero_lead',
        'cta_primary_text',
        'cta_primary_url',
        'cta_secondary_text',
        'cta_secondary_url',
        'featured_projects_title',
        'skills_title',
        'skills_description',
        'latest_posts_title',
    )


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('whatsapp_number', 'updated_at')
    fields = ('whatsapp_number', 'whatsapp_message')
