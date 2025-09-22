from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.db.models import Q

from .models import EmergencyAlert, NotificationSettings, AlertLog
from .serializers import (
    EmergencyAlertSerializer, NotificationSettingsSerializer, AlertLogSerializer
)
from patients.models import Patient


class EmergencyAlertViewSet(viewsets.ModelViewSet):
    queryset = EmergencyAlert.objects.all()
    serializer_class = EmergencyAlertSerializer
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get active (unresolved) alerts"""
        alerts = EmergencyAlert.objects.filter(is_resolved=False).order_by('-created_at')
        serializer = EmergencyAlertSerializer(alerts, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def patient_alerts(self, request):
        """Get alerts for a specific patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({'error': 'patient_id parameter required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            patient = Patient.objects.get(patient_id=patient_id)
            alerts = EmergencyAlert.objects.filter(patient=patient).order_by('-created_at')
            serializer = EmergencyAlertSerializer(alerts, many=True)
            return Response(serializer.data)
        except Patient.DoesNotExist:
            return Response({'error': 'Patient not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['post'])
    def acknowledge(self, request, pk=None):
        """Acknowledge an alert"""
        alert = self.get_object()
        alert.is_acknowledged = True
        alert.acknowledged_at = timezone.now()
        alert.acknowledged_by = request.data.get('acknowledged_by', 'Unknown')
        alert.save()
        
        # Log the action
        AlertLog.objects.create(
            alert=alert,
            action='Acknowledged',
            performed_by=alert.acknowledged_by,
            notes=request.data.get('notes', '')
        )
        
        return Response({'status': 'Alert acknowledged'})
    
    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        """Resolve an alert"""
        alert = self.get_object()
        alert.is_resolved = True
        alert.resolved_at = timezone.now()
        alert.resolution_notes = request.data.get('resolution_notes', '')
        alert.save()
        
        # Log the action
        AlertLog.objects.create(
            alert=alert,
            action='Resolved',
            performed_by=request.data.get('resolved_by', 'Unknown'),
            notes=alert.resolution_notes
        )
        
        return Response({'status': 'Alert resolved'})


class NotificationSettingsViewSet(viewsets.ModelViewSet):
    queryset = NotificationSettings.objects.all()
    serializer_class = NotificationSettingsSerializer


class AlertLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AlertLog.objects.all()
    serializer_class = AlertLogSerializer


class TriggerPanicAlertView(APIView):
    """Trigger a panic button alert"""
    
    def post(self, request):
        patient_id = request.data.get('patient_id')
        location = request.data.get('location', 'Unknown')
        
        if not patient_id:
            return Response({'error': 'patient_id required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            patient = Patient.objects.get(patient_id=patient_id)
        except Patient.DoesNotExist:
            return Response({'error': 'Patient not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
        
        # Create emergency alert
        alert = EmergencyAlert.objects.create(
            patient=patient,
            alert_type='PANIC_BUTTON',
            priority='CRITICAL',
            title='Panic Button Activated',
            message=f'Patient {patient.full_name} has activated the panic button. Immediate assistance required.',
            location=location
        )
        
        # Log the action
        AlertLog.objects.create(
            alert=alert,
            action='Created',
            performed_by='System',
            notes='Panic button triggered by patient'
        )
        
        return Response({
            'message': 'Panic alert created successfully',
            'alert': EmergencyAlertSerializer(alert).data
        })


class AcknowledgeAlertView(APIView):
    """Acknowledge an alert"""
    
    def post(self, request):
        alert_id = request.data.get('alert_id')
        acknowledged_by = request.data.get('acknowledged_by', 'Unknown')
        notes = request.data.get('notes', '')
        
        if not alert_id:
            return Response({'error': 'alert_id required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            alert = EmergencyAlert.objects.get(id=alert_id)
            alert.is_acknowledged = True
            alert.acknowledged_at = timezone.now()
            alert.acknowledged_by = acknowledged_by
            alert.save()
            
            # Log the action
            AlertLog.objects.create(
                alert=alert,
                action='Acknowledged',
                performed_by=acknowledged_by,
                notes=notes
            )
            
            return Response({
                'message': 'Alert acknowledged successfully',
                'alert': EmergencyAlertSerializer(alert).data
            })
        except EmergencyAlert.DoesNotExist:
            return Response({'error': 'Alert not found'}, 
                          status=status.HTTP_404_NOT_FOUND)


class ResolveAlertView(APIView):
    """Resolve an alert"""
    
    def post(self, request):
        alert_id = request.data.get('alert_id')
        resolved_by = request.data.get('resolved_by', 'Unknown')
        resolution_notes = request.data.get('resolution_notes', '')
        
        if not alert_id:
            return Response({'error': 'alert_id required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            alert = EmergencyAlert.objects.get(id=alert_id)
            alert.is_resolved = True
            alert.resolved_at = timezone.now()
            alert.resolution_notes = resolution_notes
            alert.save()
            
            # Log the action
            AlertLog.objects.create(
                alert=alert,
                action='Resolved',
                performed_by=resolved_by,
                notes=resolution_notes
            )
            
            return Response({
                'message': 'Alert resolved successfully',
                'alert': EmergencyAlertSerializer(alert).data
            })
        except EmergencyAlert.DoesNotExist:
            return Response({'error': 'Alert not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
