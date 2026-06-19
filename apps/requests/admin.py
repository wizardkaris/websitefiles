from django.contrib import admin

from .models import ServiceRequest


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "customer_email", "service", "status", "created_at")
    list_filter = ("status", "service", "created_at")
    search_fields = ("customer_name", "customer_email", "issue_description")

