from rest_framework import serializers
from .models import Medication, PatientMedication, MedicationReminder, MedicationCompartment
from patients.serializers import PatientSerializer


class MedicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medication
        fields = [
            'id', 'name', 'generic_name', 'dosage', 'unit', 'frequency',
            'instructions', 'side_effects', 'contraindications', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class PatientMedicationSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    medication_name = serializers.CharField(source='medication.name', read_only=True)
    
    class Meta:
        model = PatientMedication
        fields = [
            'id', 'patient', 'patient_id', 'patient_name', 'medication', 'medication_name',
            'prescribed_by', 'start_date', 'end_date', 'dosage', 'frequency',
            'times_per_day', 'specific_times', 'instructions', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class MedicationReminderSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient_medication.patient.full_name', read_only=True)
    medication_name = serializers.CharField(source='patient_medication.medication.name', read_only=True)
    dosage = serializers.CharField(source='patient_medication.dosage', read_only=True)
    is_overdue = serializers.ReadOnlyField()
    
    class Meta:
        model = MedicationReminder
        fields = [
            'id', 'patient_medication', 'patient_name', 'medication_name', 'dosage',
            'scheduled_time', 'taken_time', 'is_taken', 'is_skipped', 'notes',
            'is_overdue', 'created_at'
        ]
        read_only_fields = ['id', 'created_at', 'is_overdue']


class MedicationCompartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicationCompartment
        fields = [
            'id', 'compartment_id', 'compartment_type', 'is_available',
            'last_opened', 'notes', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
