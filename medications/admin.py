from django.contrib import admin
from .models import Medication, PatientMedication, MedicationReminder, MedicationCompartment


@admin.register(Medication)
class MedicationAdmin(admin.ModelAdmin):
    list_display = ['name', 'generic_name', 'dosage', 'unit', 'frequency', 'is_active']
    list_filter = ['unit', 'frequency', 'is_active', 'created_at']
    search_fields = ['name', 'generic_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(PatientMedication)
class PatientMedicationAdmin(admin.ModelAdmin):
    list_display = ['patient', 'medication', 'dosage', 'frequency', 'start_date', 'is_active']
    list_filter = ['frequency', 'is_active', 'start_date', 'created_at']
    search_fields = ['patient__first_name', 'patient__last_name', 'medication__name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(MedicationReminder)
class MedicationReminderAdmin(admin.ModelAdmin):
    list_display = ['patient_medication', 'scheduled_time', 'is_taken', 'is_skipped', 'is_overdue']
    list_filter = ['is_taken', 'is_skipped', 'scheduled_time', 'created_at']
    search_fields = ['patient_medication__patient__first_name', 'patient_medication__medication__name']
    readonly_fields = ['created_at', 'is_overdue']
    
    def is_overdue(self, obj):
        return obj.is_overdue
    is_overdue.boolean = True
    is_overdue.short_description = 'Overdue'


@admin.register(MedicationCompartment)
class MedicationCompartmentAdmin(admin.ModelAdmin):
    list_display = ['compartment_id', 'compartment_type', 'is_available', 'last_opened']
    list_filter = ['compartment_type', 'is_available', 'created_at']
    search_fields = ['compartment_id', 'notes']
    readonly_fields = ['created_at']
