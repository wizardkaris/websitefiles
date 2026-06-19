from django.contrib import messages
from django.views.generic import TemplateView
from django.views.generic.edit import FormView
from django.urls import reverse_lazy
import logging
from django.conf import settings
from django.core.mail import EmailMessage

from .forms import ContactForm
from .models import AboutPage, HomePage, SiteSettings

from portfolio.models import Project, Skill, Testimonial
from blog.models import Post
from services.models import Service


class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'home': HomePage.get_solo(),
                'site_settings': SiteSettings.get_solo(),
                'latest_projects': Project.objects.filter(is_featured=True)[:3],
                'latest_posts': Post.objects.published()[:3],
                'services': Service.objects.all()[:6],
                'skills': Skill.objects.all()[:8],
                'testimonials': Testimonial.objects.all()[:3],
            }
        )
        return context


class AboutView(TemplateView):
    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['about'] = AboutPage.get_solo()
        return context


class ContactView(FormView):
    template_name = 'core/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('core:contact_success')

    def form_valid(self, form):
        subject = f"[Contact] {form.cleaned_data['subject']}"
        message = (
            f"From: {form.cleaned_data['name']} <{form.cleaned_data['email']}>\n\n"
            f"{form.cleaned_data['message']}"
        )
        recipient = getattr(settings, 'CONTACT_RECIPIENT_EMAIL', getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@localhost'))
        # Use the authenticated SMTP user or the configured default sender as the envelope sender.
        from_email = getattr(settings, 'EMAIL_HOST_USER', None) or getattr(settings, 'DEFAULT_FROM_EMAIL', form.cleaned_data['email'])

        try:
            email = EmailMessage(
                subject=subject,
                body=message,
                from_email=from_email,
                to=[recipient],
                reply_to=[form.cleaned_data['email']],
            )
            email.send(fail_silently=False)
        except Exception as exc:
            logging.exception('Error sending contact email')
            form.add_error(None, 'There was a problem sending your message. Please try again later.')
            return self.form_invalid(form)

        return super().form_valid(form)


class ContactSuccessView(TemplateView):
    template_name = 'core/contact_success.html'
