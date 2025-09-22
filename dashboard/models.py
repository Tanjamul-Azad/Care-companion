from django.db import models
from patients.models import Patient


class HealthLog(models.Model):
    """Daily health logs for patients"""
    
    PERIOD_CHOICES = [
        ('MORNING', 'Morning'),
        ('AFTERNOON', 'Afternoon'),
        ('EVENING', 'Evening'),
        ('NIGHT', 'Night'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='health_logs')
    date = models.DateField()
    period = models.CharField(max_length=20, choices=PERIOD_CHOICES)
    temperature = models.FloatField(null=True, blank=True)
    pulse_rate = models.IntegerField(null=True, blank=True)
    blood_pressure_systolic = models.IntegerField(null=True, blank=True)
    blood_pressure_diastolic = models.IntegerField(null=True, blank=True)
    oxygen_saturation = models.FloatField(null=True, blank=True)
    weight = models.FloatField(null=True, blank=True)
    notes = models.TextField(blank=True)
    mood = models.CharField(max_length=50, blank=True)
    energy_level = models.IntegerField(null=True, blank=True)  # 1-10 scale
    sleep_hours = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
        unique_together = ['patient', 'date', 'period']
        verbose_name = 'Health Log'
        verbose_name_plural = 'Health Logs'
    
    def __str__(self):
        return f"{self.patient.full_name} - {self.date} ({self.get_period_display()})"


class DashboardSettings(models.Model):
    """Dashboard settings and preferences"""
    
    patient = models.OneToOneField(Patient, on_delete=models.CASCADE, related_name='dashboard_settings')
    theme = models.CharField(max_length=20, default='light', choices=[
        ('light', 'Light'),
        ('dark', 'Dark'),
        ('auto', 'Auto'),
    ])
    show_temperature = models.BooleanField(default=True)
    show_pulse = models.BooleanField(default=True)
    show_blood_pressure = models.BooleanField(default=True)
    show_oxygen = models.BooleanField(default=True)
    show_weight = models.BooleanField(default=True)
    chart_type = models.CharField(max_length=20, default='line', choices=[
        ('line', 'Line Chart'),
        ('bar', 'Bar Chart'),
        ('area', 'Area Chart'),
    ])
    refresh_interval = models.IntegerField(default=30)  # seconds
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Dashboard Settings'
        verbose_name_plural = 'Dashboard Settings'
    
    def __str__(self):
        return f"Dashboard Settings - {self.patient.full_name}"
