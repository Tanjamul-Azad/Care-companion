from rest_framework import serializers
from .models import Patient, Caregiver, PatientCaregiver


class PatientSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = Patient
        fields = [
            'id', 'patient_id', 'first_name', 'last_name', 'full_name',
            'date_of_birth', 'gender', 'phone', 'address', 'emergency_contact',
            'emergency_phone', 'medical_conditions', 'allergies', 'blood_type',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class CaregiverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Caregiver
        fields = [
            'id', 'first_name', 'last_name', 'phone', 'email',
            'relationship', 'is_primary', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class PatientCaregiverSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    caregiver_name = serializers.CharField(source='caregiver.first_name', read_only=True)
    
    class Meta:
        model = PatientCaregiver
        fields = [
            'id', 'patient', 'patient_name', 'caregiver', 'caregiver_name',
            'is_emergency_contact', 'assigned_at'
        ]
        read_only_fields = ['id', 'assigned_at']
