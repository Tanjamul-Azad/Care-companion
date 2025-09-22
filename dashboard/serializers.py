from rest_framework import serializers
from .models import HealthLog, DashboardSettings
from patients.serializers import PatientSerializer


class HealthLogSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    
    class Meta:
        model = HealthLog
        fields = [
            'id', 'patient', 'patient_id', 'patient_name', 'date', 'period',
            'temperature', 'pulse_rate', 'blood_pressure_systolic',
            'blood_pressure_diastolic', 'oxygen_saturation', 'weight',
            'notes', 'mood', 'energy_level', 'sleep_hours',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class DashboardSettingsSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    
    class Meta:
        model = DashboardSettings
        fields = [
            'id', 'patient', 'patient_id', 'patient_name', 'theme',
            'show_temperature', 'show_pulse', 'show_blood_pressure',
            'show_oxygen', 'show_weight', 'chart_type', 'refresh_interval',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
