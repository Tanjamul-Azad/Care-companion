from django.contrib import admin
from .models import HealthLog, DashboardSettings


@admin.register(HealthLog)
class HealthLogAdmin(admin.ModelAdmin):
    list_display = ['patient', 'date', 'period', 'temperature', 'pulse_rate', 'created_at']
    list_filter = ['period', 'date', 'created_at']
    search_fields = ['patient__first_name', 'patient__last_name', 'notes']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(DashboardSettings)
class DashboardSettingsAdmin(admin.ModelAdmin):
    list_display = ['patient', 'theme', 'chart_type', 'refresh_interval']
    list_filter = ['theme', 'chart_type']
    search_fields = ['patient__first_name', 'patient__last_name']
    readonly_fields = ['created_at', 'updated_at']
