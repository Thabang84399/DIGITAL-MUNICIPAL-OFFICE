from django.contrib import admin
from .models import MeterReading, ServiceRequest

@admin.register(MeterReading)
class MeterReadingAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'reading_value', 'reading_date', 'status']
    list_filter = ['status', 'reading_date']
    search_fields = ['user__username', 'reading_value']
    readonly_fields = ['reading_date', 'previous_reading']

@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ['request_id', 'user', 'category', 'status', 'created_at']
    list_filter = ['status', 'category', 'created_at']
    search_fields = ['request_id', 'user__username', 'description']
    readonly_fields = ['request_id', 'created_at', 'updated_at']

