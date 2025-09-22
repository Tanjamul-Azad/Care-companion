from django.contrib import admin
from .models import EmergencyAlert, NotificationSettings, AlertLog


@admin.register(EmergencyAlert)
class EmergencyAlertAdmin(admin.ModelAdmin):
    list_display = ['title', 'patient', 'alert_type', 'priority', 'is_acknowledged', 'is_resolved', 'created_at']
    list_filter = ['alert_type', 'priority', 'is_acknowledged', 'is_resolved', 'created_at']
    search_fields = ['title', 'message', 'patient__first_name', 'patient__last_name']
    readonly_fields = ['created_at', 'acknowledged_at', 'resolved_at']
    
    fieldsets = (
        ('Alert Information', {
            'fields': ('patient', 'alert_type', 'priority', 'title', 'message', 'location')
        }),
        ('Status', {
            'fields': ('is_acknowledged', 'is_resolved', 'acknowledged_by', 'resolution_notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'acknowledged_at', 'resolved_at')
        }),
    )


@admin.register(NotificationSettings)
class NotificationSettingsAdmin(admin.ModelAdmin):
    list_display = ['patient', 'notification_type', 'contact_info', 'is_enabled', 'send_emergency_alerts']
    list_filter = ['notification_type', 'is_enabled', 'send_emergency_alerts', 'created_at']
    search_fields = ['patient__first_name', 'patient__last_name', 'contact_info']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(AlertLog)
class AlertLogAdmin(admin.ModelAdmin):
    list_display = ['alert', 'action', 'performed_by', 'timestamp']
    list_filter = ['action', 'timestamp']
    search_fields = ['alert__title', 'performed_by']
    readonly_fields = ['timestamp']
