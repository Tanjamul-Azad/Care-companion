from django.contrib import admin
from .models import SensorType, SensorReading, VitalReading, Alert


@admin.register(SensorType)
class SensorTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'unit', 'warning_threshold', 'danger_threshold', 'is_active']
    list_filter = ['is_active', 'name']
    search_fields = ['name', 'unit']


@admin.register(SensorReading)
class SensorReadingAdmin(admin.ModelAdmin):
    list_display = ['sensor_type', 'value', 'unit', 'timestamp', 'location']
    list_filter = ['sensor_type', 'timestamp']
    search_fields = ['sensor_type__name', 'sensor_id', 'location']
    readonly_fields = ['timestamp']
    
    def unit(self, obj):
        return obj.sensor_type.unit
    unit.short_description = 'Unit'


@admin.register(VitalReading)
class VitalReadingAdmin(admin.ModelAdmin):
    list_display = ['patient', 'temperature', 'pulse_rate', 'is_normal', 'timestamp', 'is_manual']
    list_filter = ['is_manual', 'timestamp', 'patient']
    search_fields = ['patient__first_name', 'patient__last_name', 'patient__patient_id']
    readonly_fields = ['timestamp', 'is_normal']
    
    def is_normal(self, obj):
        return obj.is_normal
    is_normal.boolean = True
    is_normal.short_description = 'Normal'


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['title', 'patient', 'alert_type', 'level', 'is_read', 'is_acknowledged', 'created_at']
    list_filter = ['alert_type', 'level', 'is_read', 'is_acknowledged', 'created_at']
    search_fields = ['title', 'message', 'patient__first_name', 'patient__last_name']
    readonly_fields = ['created_at', 'acknowledged_at']
