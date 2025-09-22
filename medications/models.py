from django.db import models
from patients.models import Patient


class Medication(models.Model):
    """Medication information"""
    
    FREQUENCY_CHOICES = [
        ('ONCE_DAILY', 'Once Daily'),
        ('TWICE_DAILY', 'Twice Daily'),
        ('THRICE_DAILY', 'Thrice Daily'),
        ('FOUR_TIMES_DAILY', 'Four Times Daily'),
        ('EVERY_6_HOURS', 'Every 6 Hours'),
        ('EVERY_8_HOURS', 'Every 8 Hours'),
        ('EVERY_12_HOURS', 'Every 12 Hours'),
        ('AS_NEEDED', 'As Needed'),
    ]
    
    UNIT_CHOICES = [
        ('MG', 'Milligrams (mg)'),
        ('ML', 'Milliliters (ml)'),
        ('TABLETS', 'Tablets'),
        ('CAPSULES', 'Capsules'),
        ('DROPS', 'Drops'),
        ('PATCHES', 'Patches'),
    ]
    
    name = models.CharField(max_length=200)
    generic_name = models.CharField(max_length=200, blank=True)
    dosage = models.CharField(max_length=100)
    unit = models.CharField(max_length=20, choices=UNIT_CHOICES)
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES)
    instructions = models.TextField(blank=True)
    side_effects = models.TextField(blank=True)
    contraindications = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Medication'
        verbose_name_plural = 'Medications'
    
    def __str__(self):
        return f"{self.name} ({self.dosage} {self.unit})"


class PatientMedication(models.Model):
    """Patient's medication schedule"""
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medications')
    medication = models.ForeignKey(Medication, on_delete=models.CASCADE, related_name='patient_medications')
    prescribed_by = models.CharField(max_length=200, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    dosage = models.CharField(max_length=100)
    frequency = models.CharField(max_length=20, choices=Medication.FREQUENCY_CHOICES)
    times_per_day = models.PositiveIntegerField(default=1)
    specific_times = models.JSONField(default=list, blank=True)  # ["08:00", "14:00", "20:00"]
    instructions = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['patient', 'medication']
        unique_together = ['patient', 'medication']
        verbose_name = 'Patient Medication'
        verbose_name_plural = 'Patient Medications'
    
    def __str__(self):
        return f"{self.patient.full_name} - {self.medication.name}"


class MedicationReminder(models.Model):
    """Individual medication reminders"""
    
    patient_medication = models.ForeignKey(PatientMedication, on_delete=models.CASCADE, related_name='reminders')
    scheduled_time = models.DateTimeField()
    taken_time = models.DateTimeField(null=True, blank=True)
    is_taken = models.BooleanField(default=False)
    is_skipped = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['scheduled_time']
        verbose_name = 'Medication Reminder'
        verbose_name_plural = 'Medication Reminders'
    
    def __str__(self):
        status = "Taken" if self.is_taken else "Skipped" if self.is_skipped else "Pending"
        return f"{self.patient_medication.patient.full_name} - {self.patient_medication.medication.name} at {self.scheduled_time.strftime('%H:%M')} ({status})"
    
    @property
    def is_overdue(self):
        """Check if reminder is overdue"""
        from django.utils import timezone
        return not self.is_taken and not self.is_skipped and self.scheduled_time < timezone.now()


class MedicationCompartment(models.Model):
    """Physical medication compartments in the device"""
    
    COMPARTMENT_TYPES = [
        ('MORNING', 'Morning'),
        ('AFTERNOON', 'Afternoon'),
        ('EVENING', 'Evening'),
        ('NIGHT', 'Night'),
        ('EMERGENCY', 'Emergency'),
    ]
    
    compartment_id = models.CharField(max_length=20, unique=True)
    compartment_type = models.CharField(max_length=20, choices=COMPARTMENT_TYPES)
    is_available = models.BooleanField(default=True)
    last_opened = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['compartment_id']
        verbose_name = 'Medication Compartment'
        verbose_name_plural = 'Medication Compartments'
    
    def __str__(self):
        return f"Compartment {self.compartment_id} ({self.get_compartment_type_display()})"
