from django.contrib import admin
from .models import Patient, Caregiver, PatientCaregiver


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['patient_id', 'full_name', 'gender', 'date_of_birth', 'is_active', 'created_at']
    list_filter = ['gender', 'is_active', 'created_at']
    search_fields = ['patient_id', 'first_name', 'last_name', 'phone']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'patient_id', 'first_name', 'last_name', 'date_of_birth', 'gender')
        }),
        ('Contact Information', {
            'fields': ('phone', 'address')
        }),
        ('Emergency Information', {
            'fields': ('emergency_contact', 'emergency_phone')
        }),
        ('Medical Information', {
            'fields': ('medical_conditions', 'allergies', 'blood_type')
        }),
        ('Status', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )


@admin.register(Caregiver)
class CaregiverAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'phone', 'email', 'relationship', 'is_primary']
    list_filter = ['relationship', 'is_primary', 'created_at']
    search_fields = ['first_name', 'last_name', 'phone', 'email']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(PatientCaregiver)
class PatientCaregiverAdmin(admin.ModelAdmin):
    list_display = ['patient', 'caregiver', 'is_emergency_contact', 'assigned_at']
    list_filter = ['is_emergency_contact', 'assigned_at']
    search_fields = ['patient__first_name', 'patient__last_name', 'caregiver__first_name', 'caregiver__last_name']
