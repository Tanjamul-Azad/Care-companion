from rest_framework import serializers
from .models import EmergencyAlert, NotificationSettings, AlertLog
from patients.serializers import PatientSerializer


class EmergencyAlertSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    
    class Meta:
        model = EmergencyAlert
        fields = [
            'id', 'patient', 'patient_id', 'patient_name', 'alert_type',
            'priority', 'title', 'message', 'location', 'is_acknowledged',
            'is_resolved', 'created_at', 'acknowledged_at', 'resolved_at',
            'acknowledged_by', 'resolution_notes'
        ]
        read_only_fields = ['id', 'created_at', 'acknowledged_at', 'resolved_at']


class NotificationSettingsSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    
    class Meta:
        model = NotificationSettings
        fields = [
            'id', 'patient', 'patient_id', 'patient_name', 'notification_type',
            'is_enabled', 'contact_info', 'send_vital_alerts',
            'send_medication_reminders', 'send_emergency_alerts',
            'send_system_alerts', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class AlertLogSerializer(serializers.ModelSerializer):
    alert_title = serializers.CharField(source='alert.title', read_only=True)
    
    class Meta:
        model = AlertLog
        fields = [
            'id', 'alert', 'alert_title', 'action', 'performed_by',
            'notes', 'timestamp'
        ]
        read_only_fields = ['id', 'timestamp']
