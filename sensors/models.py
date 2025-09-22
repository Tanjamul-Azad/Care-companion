from django.db import models
from patients.models import Patient


class SensorType(models.Model):
    """Different types of sensors in the system"""
    
    SENSOR_TYPES = [
        ('TEMP', 'Temperature'),
        ('PULSE', 'Pulse/Heart Rate'),
        ('GAS', 'Gas Detection'),
        ('FLAME', 'Flame Detection'),
        ('ULTRASONIC', 'Ultrasonic/Obstacle'),
    ]
    
    name = models.CharField(max_length=50, choices=SENSOR_TYPES, unique=True)
    unit = models.CharField(max_length=20)  # °C, BPM, PPM, etc.
    min_value = models.FloatField(null=True, blank=True)
    max_value = models.FloatField(null=True, blank=True)
    warning_threshold = models.FloatField(null=True, blank=True)
    danger_threshold = models.FloatField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Sensor Type'
        verbose_name_plural = 'Sensor Types'
    
    def __str__(self):
        return f"{self.get_name_display()} ({self.unit})"


class SensorReading(models.Model):
    """Raw sensor readings from hardware"""
    
    sensor_type = models.ForeignKey(SensorType, on_delete=models.CASCADE, related_name='readings')
    value = models.FloatField()
    raw_value = models.FloatField(null=True, blank=True)  # Raw ADC value
    timestamp = models.DateTimeField(auto_now_add=True)
    sensor_id = models.CharField(max_length=50, blank=True)  # Physical sensor identifier
    location = models.CharField(max_length=100, blank=True)  # Room or location
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'Sensor Reading'
        verbose_name_plural = 'Sensor Readings'
    
    def __str__(self):
        return f"{self.sensor_type.name}: {self.value} {self.sensor_type.unit} at {self.timestamp}"


class VitalReading(models.Model):
    """Processed vital signs readings for patients"""
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='vital_readings')
    temperature = models.FloatField(null=True, blank=True)  # °C
    pulse_rate = models.IntegerField(null=True, blank=True)  # BPM
    blood_pressure_systolic = models.IntegerField(null=True, blank=True)  # mmHg
    blood_pressure_diastolic = models.IntegerField(null=True, blank=True)  # mmHg
    oxygen_saturation = models.FloatField(null=True, blank=True)  # %
    timestamp = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    is_manual = models.BooleanField(default=False)  # Manual entry vs sensor reading
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'Vital Reading'
        verbose_name_plural = 'Vital Readings'
    
    def __str__(self):
        return f"{self.patient.full_name} - {self.timestamp.strftime('%Y-%m-%d %H:%M')}"
    
    @property
    def is_normal(self):
        """Check if all vital signs are within normal ranges"""
        normal_temp = 36.1 <= self.temperature <= 37.2 if self.temperature else True
        normal_pulse = 60 <= self.pulse_rate <= 100 if self.pulse_rate else True
        normal_bp = (90 <= self.blood_pressure_systolic <= 140 and 
                   60 <= self.blood_pressure_diastolic <= 90) if self.blood_pressure_systolic else True
        normal_spo2 = 95 <= self.oxygen_saturation <= 100 if self.oxygen_saturation else True
        
        return normal_temp and normal_pulse and normal_bp and normal_spo2


class Alert(models.Model):
    """System alerts and notifications"""
    
    ALERT_TYPES = [
        ('VITAL', 'Vital Sign Alert'),
        ('MEDICATION', 'Medication Reminder'),
        ('EMERGENCY', 'Emergency Alert'),
        ('SENSOR', 'Sensor Alert'),
        ('SYSTEM', 'System Alert'),
    ]
    
    ALERT_LEVELS = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('CRITICAL', 'Critical'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='alerts', null=True, blank=True)
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPES)
    level = models.CharField(max_length=10, choices=ALERT_LEVELS)
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    is_acknowledged = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    acknowledged_at = models.DateTimeField(null=True, blank=True)
    acknowledged_by = models.CharField(max_length=100, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Alert'
        verbose_name_plural = 'Alerts'
    
    def __str__(self):
        return f"{self.get_level_display()} - {self.title}"
