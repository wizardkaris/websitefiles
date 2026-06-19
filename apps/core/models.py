from django.db import models


class SiteSettings(models.Model):
    whatsapp_number = models.CharField(
        max_length=32,
        blank=True,
        help_text='Enter the WhatsApp number in international format, e.g. +1234567890',
    )
    whatsapp_message = models.CharField(
        max_length=255,
        blank=True,
        default='Hi, I would like to learn more about your services.',
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return 'Site Settings'

    def save(self, *args, **kwargs):
        self.__class__.objects.exclude(pk=self.pk).delete()
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, created = cls.objects.get_or_create()
        return obj


class AboutPage(models.Model):
    title = models.CharField(max_length=200, default='About Me')
    subtitle = models.CharField(max_length=255, blank=True)
    content = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='about/', blank=True, null=True)
    cv_file = models.FileField(upload_to='about/cv/', blank=True, null=True)
    learn_more_url = models.URLField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'About Page'
        verbose_name_plural = 'About Page'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.__class__.objects.exclude(pk=self.pk).delete()
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        default_content = (
            "<p>Software developer, tech enthusiast, computer repair technician, and system administrator with experience building modern web applications, managing Linux servers, and supporting customers.</p>"
            "<p>Explore my portfolio, read my blog, and get in touch to discuss your next project.</p>"
        )
        obj, created = cls.objects.get_or_create(
            defaults={
                'title': 'About Me',
                'subtitle': 'Software developer, tech enthusiast, computer repair technician, and system administrator.',
                'content': default_content,
            }
        )
        return obj


class HomePage(models.Model):
    hero_title = models.CharField(max_length=200, default='Wizard Tech Hub')
    hero_subtitle = models.CharField(max_length=255, default='Professional portfolio and tech services')
    hero_lead = models.TextField(blank=True, default='A modern platform for development showcases, technology writing, and computer repair services.')
    cta_primary_text = models.CharField(max_length=100, blank=True, default='View Portfolio')
    cta_primary_url = models.CharField(max_length=255, blank=True, default='/portfolio/')
    cta_secondary_text = models.CharField(max_length=100, blank=True, default='Book Service')
    cta_secondary_url = models.CharField(max_length=255, blank=True, default='/bookings/')
    featured_projects_title = models.CharField(max_length=200, blank=True, default='Featured Projects')
    skills_title = models.CharField(max_length=200, blank=True, default='Skills')
    skills_description = models.TextField(blank=True, default='Development, repair, administration, and support.')
    latest_posts_title = models.CharField(max_length=200, blank=True, default='Latest Posts')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Homepage Content'
        verbose_name_plural = 'Homepage Content'

    def __str__(self):
        return 'Homepage Content'

    def save(self, *args, **kwargs):
        self.__class__.objects.exclude(pk=self.pk).delete()
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, created = cls.objects.get_or_create()
        return obj
