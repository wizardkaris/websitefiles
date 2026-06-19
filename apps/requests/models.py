from django.conf import settings
from django.db import models

from services.models import Service


class ServiceRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        SUBMITTED = 'submitted', 'Submitted'
        IN_PROGRESS = 'in_progress', 'In Progress'
        COMPLETED = 'completed', 'Completed'
        CANCELED = 'canceled', 'Canceled'

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name='service_requests',
        blank=True,
        null=True,
    )
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name='service_requests')

    customer_name = models.CharField(max_length=120)
    customer_email = models.EmailField()

    device_details = models.TextField(blank=True, default='')
    issue_description = models.TextField()
    attachment = models.ImageField(upload_to='service_requests/', blank=True, null=True)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.SUBMITTED)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.service.name} ({self.status})"

