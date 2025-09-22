from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Patient, Caregiver, PatientCaregiver
from .serializers import PatientSerializer, CaregiverSerializer, PatientCaregiverSerializer


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    
    @action(detail=True, methods=['get'])
    def vitals(self, request, pk=None):
        """Get latest vitals for a patient"""
        patient = self.get_object()
        from sensors.models import VitalReading
        vitals = VitalReading.objects.filter(patient=patient).order_by('-timestamp')[:10]
        from sensors.serializers import VitalReadingSerializer
        serializer = VitalReadingSerializer(vitals, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def health_log(self, request, pk=None):
        """Get health log for a patient"""
        patient = self.get_object()
        from dashboard.models import HealthLog
        logs = HealthLog.objects.filter(patient=patient).order_by('-date')
        from dashboard.serializers import HealthLogSerializer
        serializer = HealthLogSerializer(logs, many=True)
        return Response(serializer.data)


class CaregiverViewSet(viewsets.ModelViewSet):
    queryset = Caregiver.objects.all()
    serializer_class = CaregiverSerializer
    
    @action(detail=True, methods=['get'])
    def patients(self, request, pk=None):
        """Get patients assigned to a caregiver"""
        caregiver = self.get_object()
        assignments = PatientCaregiver.objects.filter(caregiver=caregiver)
        serializer = PatientCaregiverSerializer(assignments, many=True)
        return Response(serializer.data)


def db_access_view(request):
    """Manual database access view"""
    # Get all patients
    patients = Patient.objects.all()
    patient_data = []
    
    for patient in patients:
        patient_data.append({
            'id': patient.id,
            'name': patient.name,
            'age': patient.age,
            'blood_type': patient.blood_type,
            'created_at': patient.created_at
        })
    
    # Get statistics
    total_patients = Patient.objects.count()
    adult_patients = Patient.objects.filter(age__gte=18).count()
    
    return JsonResponse({
        'patients': patient_data,
        'statistics': {
            'total_patients': total_patients,
            'adult_patients': adult_patients
        }
    })
