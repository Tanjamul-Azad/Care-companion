from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils import timezone
from datetime import datetime, timedelta, date
from django.db.models import Q

from .models import Medication, PatientMedication, MedicationReminder, MedicationCompartment
from .serializers import (
    MedicationSerializer, PatientMedicationSerializer, 
    MedicationReminderSerializer, MedicationCompartmentSerializer
)
from patients.models import Patient


class MedicationViewSet(viewsets.ModelViewSet):
    queryset = Medication.objects.all()
    serializer_class = MedicationSerializer


class PatientMedicationViewSet(viewsets.ModelViewSet):
    queryset = PatientMedication.objects.all()
    serializer_class = PatientMedicationSerializer
    
    @action(detail=False, methods=['get'])
    def patient_medications(self, request):
        """Get medications for a specific patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({'error': 'patient_id parameter required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            patient = Patient.objects.get(patient_id=patient_id)
            medications = PatientMedication.objects.filter(patient=patient, is_active=True)
            serializer = PatientMedicationSerializer(medications, many=True)
            return Response(serializer.data)
        except Patient.DoesNotExist:
            return Response({'error': 'Patient not found'}, 
                          status=status.HTTP_404_NOT_FOUND)


class MedicationReminderViewSet(viewsets.ModelViewSet):
    queryset = MedicationReminder.objects.all()
    serializer_class = MedicationReminderSerializer
    
    @action(detail=True, methods=['post'])
    def mark_taken(self, request, pk=None):
        """Mark medication as taken"""
        reminder = self.get_object()
        reminder.is_taken = True
        reminder.taken_time = timezone.now()
        reminder.notes = request.data.get('notes', '')
        reminder.save()
        return Response({'status': 'Medication marked as taken'})
    
    @action(detail=True, methods=['post'])
    def mark_skipped(self, request, pk=None):
        """Mark medication as skipped"""
        reminder = self.get_object()
        reminder.is_skipped = True
        reminder.notes = request.data.get('notes', '')
        reminder.save()
        return Response({'status': 'Medication marked as skipped'})


class MedicationCompartmentViewSet(viewsets.ModelViewSet):
    queryset = MedicationCompartment.objects.all()
    serializer_class = MedicationCompartmentSerializer
    
    @action(detail=True, methods=['post'])
    def open_compartment(self, request, pk=None):
        """Simulate opening a medication compartment"""
        compartment = self.get_object()
        compartment.last_opened = timezone.now()
        compartment.save()
        return Response({'status': f'Compartment {compartment.compartment_id} opened'})


class ScheduleRemindersView(APIView):
    """Schedule medication reminders for today"""
    
    def post(self, request):
        """Create reminders for today based on patient medications"""
        patient_id = request.data.get('patient_id')
        if not patient_id:
            return Response({'error': 'patient_id required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            patient = Patient.objects.get(patient_id=patient_id)
        except Patient.DoesNotExist:
            return Response({'error': 'Patient not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
        
        today = date.today()
        created_reminders = []
        
        # Get active medications for the patient
        patient_medications = PatientMedication.objects.filter(
            patient=patient, 
            is_active=True,
            start_date__lte=today
        ).filter(
            Q(end_date__isnull=True) | Q(end_date__gte=today)
        )
        
        for pm in patient_medications:
            # Check if reminders already exist for today
            existing_reminders = MedicationReminder.objects.filter(
                patient_medication=pm,
                scheduled_time__date=today
            )
            
            if not existing_reminders.exists():
                # Create reminders based on specific times
                if pm.specific_times:
                    for time_str in pm.specific_times:
                        scheduled_time = datetime.combine(today, datetime.strptime(time_str, '%H:%M').time())
                        scheduled_time = timezone.make_aware(scheduled_time)
                        
                        reminder = MedicationReminder.objects.create(
                            patient_medication=pm,
                            scheduled_time=scheduled_time
                        )
                        created_reminders.append(MedicationReminderSerializer(reminder).data)
        
        return Response({
            'message': f'Created {len(created_reminders)} reminders for today',
            'reminders': created_reminders
        })


class TodayRemindersView(APIView):
    """Get today's medication reminders for a patient"""
    
    def get(self, request):
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({'error': 'patient_id parameter required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            patient = Patient.objects.get(patient_id=patient_id)
        except Patient.DoesNotExist:
            return Response({'error': 'Patient not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
        
        today = date.today()
        reminders = MedicationReminder.objects.filter(
            patient_medication__patient=patient,
            scheduled_time__date=today
        ).order_by('scheduled_time')
        
        serializer = MedicationReminderSerializer(reminders, many=True)
        return Response(serializer.data)


class MarkMedicationTakenView(APIView):
    """Mark a medication reminder as taken"""
    
    def post(self, request):
        reminder_id = request.data.get('reminder_id')
        notes = request.data.get('notes', '')
        
        if not reminder_id:
            return Response({'error': 'reminder_id required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            reminder = MedicationReminder.objects.get(id=reminder_id)
            reminder.is_taken = True
            reminder.taken_time = timezone.now()
            reminder.notes = notes
            reminder.save()
            
            return Response({
                'message': 'Medication marked as taken',
                'reminder': MedicationReminderSerializer(reminder).data
            })
        except MedicationReminder.DoesNotExist:
            return Response({'error': 'Reminder not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
