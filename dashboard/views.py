from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils import timezone
from datetime import datetime, timedelta, date
from django.db.models import Avg, Max, Min, Count
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
import json

from .models import HealthLog, DashboardSettings
from .serializers import HealthLogSerializer, DashboardSettingsSerializer
from patients.models import Patient
from sensors.models import VitalReading, Alert
from medications.models import MedicationReminder


class DashboardView(APIView):
    """Main dashboard view - requires login"""
    
    def get(self, request):
        # Check if user is authenticated
        if not request.user.is_authenticated:
            from django.shortcuts import redirect
            return redirect('login')
        
        # Get current user's patient profile
        current_patient = None
        try:
            current_patient = request.user.patient_profile
        except Patient.DoesNotExist:
            current_patient = None
        
        # Get all patients for the dropdown
        patients = Patient.objects.filter(is_active=True)
        
        context = {
            'patients': patients,
            'current_patient': current_patient,
            'user': request.user,
        }
        return render(request, 'dashboard/index.html', context)


class HealthLogViewSet(viewsets.ModelViewSet):
    queryset = HealthLog.objects.all()
    serializer_class = HealthLogSerializer
    
    @action(detail=False, methods=['get'])
    def patient_logs(self, request):
        """Get health logs for a specific patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({'error': 'patient_id parameter required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            patient = Patient.objects.get(patient_id=patient_id)
            logs = HealthLog.objects.filter(patient=patient).order_by('-date', '-created_at')
            serializer = HealthLogSerializer(logs, many=True)
            return Response(serializer.data)
        except Patient.DoesNotExist:
            return Response({'error': 'Patient not found'}, 
                          status=status.HTTP_404_NOT_FOUND)


class DashboardSettingsViewSet(viewsets.ModelViewSet):
    queryset = DashboardSettings.objects.all()
    serializer_class = DashboardSettingsSerializer


class DashboardOverviewView(APIView):
    """Get dashboard overview data"""
    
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
        
        # Get latest vital readings
        latest_vitals = VitalReading.objects.filter(patient=patient).order_by('-timestamp').first()
        
        # Get today's health log
        today = date.today()
        today_log = HealthLog.objects.filter(patient=patient, date=today).first()
        
        # Get active alerts
        active_alerts = Alert.objects.filter(
            patient=patient, 
            is_read=False
        ).order_by('-created_at')[:5]
        
        # Get today's medication reminders
        today_reminders = MedicationReminder.objects.filter(
            patient_medication__patient=patient,
            scheduled_time__date=today
        ).order_by('scheduled_time')
        
        # Get health trends (last 7 days)
        week_ago = today - timedelta(days=7)
        recent_logs = HealthLog.objects.filter(
            patient=patient,
            date__gte=week_ago
        ).order_by('date')
        
        # Calculate averages
        avg_temp = recent_logs.aggregate(avg=Avg('temperature'))['avg']
        avg_pulse = recent_logs.aggregate(avg=Avg('pulse_rate'))['avg']
        avg_weight = recent_logs.aggregate(avg=Avg('weight'))['avg']
        
        overview_data = {
            'patient': {
                'name': patient.full_name,
                'patient_id': patient.patient_id,
                'age': patient.date_of_birth,
            },
            'latest_vitals': {
                'temperature': latest_vitals.temperature if latest_vitals else None,
                'pulse_rate': latest_vitals.pulse_rate if latest_vitals else None,
                'blood_pressure': f"{latest_vitals.blood_pressure_systolic}/{latest_vitals.blood_pressure_diastolic}" if latest_vitals and latest_vitals.blood_pressure_systolic else None,
                'oxygen_saturation': latest_vitals.oxygen_saturation if latest_vitals else None,
                'timestamp': latest_vitals.timestamp if latest_vitals else None,
            },
            'today_log': HealthLogSerializer(today_log).data if today_log else None,
            'active_alerts': len(active_alerts),
            'today_medications': len(today_reminders.filter(is_taken=False)),
            'health_trends': {
                'avg_temperature': round(avg_temp, 1) if avg_temp else None,
                'avg_pulse_rate': round(avg_pulse, 1) if avg_pulse else None,
                'avg_weight': round(avg_weight, 1) if avg_weight else None,
            },
            'alerts': [
                {
                    'id': alert.id,
                    'title': alert.title,
                    'level': alert.level,
                    'created_at': alert.created_at,
                }
                for alert in active_alerts
            ],
            'medications': [
                {
                    'id': reminder.id,
                    'medication_name': reminder.patient_medication.medication.name,
                    'scheduled_time': reminder.scheduled_time,
                    'is_taken': reminder.is_taken,
                    'is_overdue': reminder.is_overdue,
                }
                for reminder in today_reminders
            ]
        }
        
        return Response(overview_data)


class VitalsChartView(APIView):
    """Get vitals data for charts"""
    
    def get(self, request):
        patient_id = request.query_params.get('patient_id')
        days = int(request.query_params.get('days', 7))
        
        if not patient_id:
            return Response({'error': 'patient_id parameter required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            patient = Patient.objects.get(patient_id=patient_id)
        except Patient.DoesNotExist:
            return Response({'error': 'Patient not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
        
        # Get data for the specified number of days
        end_date = date.today()
        start_date = end_date - timedelta(days=days)
        
        vitals = VitalReading.objects.filter(
            patient=patient,
            timestamp__date__gte=start_date,
            timestamp__date__lte=end_date
        ).order_by('timestamp')
        
        # Prepare chart data
        chart_data = {
            'labels': [],
            'temperature': [],
            'pulse_rate': [],
            'blood_pressure_systolic': [],
            'blood_pressure_diastolic': [],
            'oxygen_saturation': [],
        }
        
        for vital in vitals:
            chart_data['labels'].append(vital.timestamp.strftime('%Y-%m-%d %H:%M'))
            chart_data['temperature'].append(vital.temperature)
            chart_data['pulse_rate'].append(vital.pulse_rate)
            chart_data['blood_pressure_systolic'].append(vital.blood_pressure_systolic)
            chart_data['blood_pressure_diastolic'].append(vital.blood_pressure_diastolic)
            chart_data['oxygen_saturation'].append(vital.oxygen_saturation)
        
        return Response(chart_data)


class MedicationRemindersView(APIView):
    """Get medication reminders for dashboard"""
    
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
        
        # Get today's reminders
        today = date.today()
        reminders = MedicationReminder.objects.filter(
            patient_medication__patient=patient,
            scheduled_time__date=today
        ).order_by('scheduled_time')
        
        reminder_data = []
        for reminder in reminders:
            reminder_data.append({
                'id': reminder.id,
                'medication_name': reminder.patient_medication.medication.name,
                'dosage': reminder.patient_medication.dosage,
                'scheduled_time': reminder.scheduled_time,
                'is_taken': reminder.is_taken,
                'is_skipped': reminder.is_skipped,
                'is_overdue': reminder.is_overdue,
                'notes': reminder.notes,
            })
        
        return Response(reminder_data)


class AlertsSummaryView(APIView):
    """Get alerts summary for dashboard"""
    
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
        
        # Get alerts summary
        total_alerts = Alert.objects.filter(patient=patient).count()
        unread_alerts = Alert.objects.filter(patient=patient, is_read=False).count()
        critical_alerts = Alert.objects.filter(patient=patient, level='CRITICAL', is_read=False).count()
        
        # Get recent alerts
        recent_alerts = Alert.objects.filter(patient=patient).order_by('-created_at')[:10]
        
        alerts_data = []
        for alert in recent_alerts:
            alerts_data.append({
                'id': alert.id,
                'title': alert.title,
                'level': alert.level,
                'alert_type': alert.alert_type,
                'is_read': alert.is_read,
                'created_at': alert.created_at,
            })
        
        summary = {
            'total_alerts': total_alerts,
            'unread_alerts': unread_alerts,
            'critical_alerts': critical_alerts,
            'recent_alerts': alerts_data,
        }
        
        return Response(summary)
