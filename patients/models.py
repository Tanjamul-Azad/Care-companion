from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Patient(models.Model):
    """Patient model for storing patient information"""
    
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    patient_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=100)
    emergency_phone = models.CharField(max_length=15)
    medical_conditions = models.TextField(blank=True)
    allergies = models.TextField(blank=True)
    blood_type = models.CharField(max_length=10, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.patient_id})"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Caregiver(models.Model):
    """Caregiver model for storing caregiver information"""
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='caregiver_profile')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    relationship = models.CharField(max_length=50)  # Son, Daughter, Spouse, etc.
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-is_primary', 'first_name']
        verbose_name = 'Caregiver'
        verbose_name_plural = 'Caregivers'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.relationship})"


class PatientCaregiver(models.Model):
    """Many-to-many relationship between patients and caregivers"""
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='caregivers')
    caregiver = models.ForeignKey(Caregiver, on_delete=models.CASCADE, related_name='patients')
    assigned_at = models.DateTimeField(auto_now_add=True)
    is_emergency_contact = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ['patient', 'caregiver']
        verbose_name = 'Patient-Caregiver Assignment'
        verbose_name_plural = 'Patient-Caregiver Assignments'
    
    def __str__(self):
        return f"{self.patient.full_name} - {self.caregiver.first_name} {self.caregiver.last_name}"
