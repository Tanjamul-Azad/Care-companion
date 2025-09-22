from django.db import models
from patients.models import Patient


class EmergencyAlert(models.Model):
    """Emergency alerts and SOS signals"""
    
    ALERT_TYPES = [
        ('PANIC_BUTTON', 'Panic Button'),
        ('FALL_DETECTION', 'Fall Detection'),
        ('VITAL_EMERGENCY', 'Vital Sign Emergency'),
        ('MEDICATION_OVERDUE', 'Medication Overdue'),
        ('GAS_LEAK', 'Gas Leak'),
        ('FIRE_DETECTED', 'Fire Detected'),
        ('SYSTEM_FAILURE', 'System Failure'),
    ]
    
    PRIORITY_LEVELS = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('CRITICAL', 'Critical'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='emergency_alerts')
    alert_type = models.CharField(max_length=30, choices=ALERT_TYPES)
    priority = models.CharField(max_length=10, choices=PRIORITY_LEVELS)
    title = models.CharField(max_length=200)
    message = models.TextField()
    location = models.CharField(max_length=200, blank=True)
    is_acknowledged = models.BooleanField(default=False)
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    acknowledged_at = models.DateTimeField(null=True, blank=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    acknowledged_by = models.CharField(max_length=100, blank=True)
    resolution_notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Emergency Alert'
        verbose_name_plural = 'Emergency Alerts'
    
    def __str__(self):
        return f"{self.get_priority_display()} - {self.title} ({self.patient.full_name})"


class NotificationSettings(models.Model):
    """Notification settings for patients and caregivers"""
    
    NOTIFICATION_TYPES = [
        ('EMAIL', 'Email'),
        ('SMS', 'SMS'),
        ('PUSH', 'Push Notification'),
        ('CALL', 'Phone Call'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='notification_settings')
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    is_enabled = models.BooleanField(default=True)
    contact_info = models.CharField(max_length=200)  # Email, phone number, etc.
    send_vital_alerts = models.BooleanField(default=True)
    send_medication_reminders = models.BooleanField(default=True)
    send_emergency_alerts = models.BooleanField(default=True)
    send_system_alerts = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['patient', 'notification_type', 'contact_info']
        verbose_name = 'Notification Setting'
        verbose_name_plural = 'Notification Settings'
    
    def __str__(self):
        return f"{self.patient.full_name} - {self.get_notification_type_display()}"


class AlertLog(models.Model):
    """Log of all alert activities"""
    
    alert = models.ForeignKey(EmergencyAlert, on_delete=models.CASCADE, related_name='logs')
    action = models.CharField(max_length=50)  # Created, Acknowledged, Resolved, etc.
    performed_by = models.CharField(max_length=100)
    notes = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'Alert Log'
        verbose_name_plural = 'Alert Logs'
    
    def __str__(self):
        return f"{self.alert.title} - {self.action} by {self.performed_by}"
