from django.contrib import admin

from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer', 'service_name', 'scheduled_for', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__username', 'service_name', 'issue_description')
    readonly_fields = ('created_at', 'customer')
    date_hierarchy = 'scheduled_for'

