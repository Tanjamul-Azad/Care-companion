from rest_framework import serializers
from .models import SensorType, SensorReading, VitalReading, Alert
from patients.serializers import PatientSerializer


class SensorTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = SensorType
        fields = [
            'id', 'name', 'unit', 'min_value', 'max_value',
            'warning_threshold', 'danger_threshold', 'is_active', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class SensorReadingSerializer(serializers.ModelSerializer):
    sensor_type_name = serializers.CharField(source='sensor_type.name', read_only=True)
    unit = serializers.CharField(source='sensor_type.unit', read_only=True)
    
    class Meta:
        model = SensorReading
        fields = [
            'id', 'sensor_type', 'sensor_type_name', 'value', 'unit',
            'raw_value', 'timestamp', 'sensor_id', 'location'
        ]
        read_only_fields = ['id', 'timestamp']


class VitalReadingSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    is_normal = serializers.ReadOnlyField()
    
    class Meta:
        model = VitalReading
        fields = [
            'id', 'patient', 'patient_id', 'patient_name', 'temperature',
            'pulse_rate', 'blood_pressure_systolic', 'blood_pressure_diastolic',
            'oxygen_saturation', 'timestamp', 'notes', 'is_manual', 'is_normal'
        ]
        read_only_fields = ['id', 'timestamp', 'is_normal']


class AlertSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    
    class Meta:
        model = Alert
        fields = [
            'id', 'patient', 'patient_id', 'patient_name', 'alert_type',
            'level', 'title', 'message', 'is_read', 'is_acknowledged',
            'created_at', 'acknowledged_at', 'acknowledged_by'
        ]
        read_only_fields = ['id', 'created_at', 'acknowledged_at']
