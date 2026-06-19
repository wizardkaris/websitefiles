from django.contrib import admin

from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'booking_enabled')
    list_filter = ('booking_enabled',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}

