from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils import timezone
from datetime import datetime, timedelta
import random
import json

from .models import SensorType, SensorReading, VitalReading, Alert
from .serializers import (
    SensorTypeSerializer, SensorReadingSerializer, 
    VitalReadingSerializer, AlertSerializer
)
from patients.models import Patient


class SensorTypeViewSet(viewsets.ModelViewSet):
    queryset = SensorType.objects.all()
    serializer_class = SensorTypeSerializer


class SensorReadingViewSet(viewsets.ModelViewSet):
    queryset = SensorReading.objects.all()
    serializer_class = SensorReadingSerializer
    
    @action(detail=False, methods=['get'])
    def latest(self, request):
        """Get latest readings from all sensors"""
        latest_readings = {}
        for sensor_type in SensorType.objects.filter(is_active=True):
            latest = SensorReading.objects.filter(
                sensor_type=sensor_type
            ).order_by('-timestamp').first()
            if latest:
                latest_readings[sensor_type.name] = SensorReadingSerializer(latest).data
        return Response(latest_readings)


class VitalReadingViewSet(viewsets.ModelViewSet):
    queryset = VitalReading.objects.all()
    serializer_class = VitalReadingSerializer
    
    @action(detail=False, methods=['get'])
    def latest(self, request):
        """Get latest vital readings for all patients"""
        latest_vitals = {}
        for patient in Patient.objects.filter(is_active=True):
            latest = VitalReading.objects.filter(
                patient=patient
            ).order_by('-timestamp').first()
            if latest:
                latest_vitals[patient.patient_id] = VitalReadingSerializer(latest).data
        return Response(latest_vitals)
    
    @action(detail=False, methods=['get'])
    def patient_history(self, request):
        """Get vital history for a specific patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({'error': 'patient_id parameter required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        patient = get_object_or_404(Patient, patient_id=patient_id)
        vitals = VitalReading.objects.filter(patient=patient).order_by('-timestamp')
        
        # Filter by date range if provided
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        
        if start_date:
            vitals = vitals.filter(timestamp__date__gte=start_date)
        if end_date:
            vitals = vitals.filter(timestamp__date__lte=end_date)
        
        serializer = VitalReadingSerializer(vitals, many=True)
        return Response(serializer.data)


class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    
    @action(detail=True, methods=['post'])
    def acknowledge(self, request, pk=None):
        """Acknowledge an alert"""
        alert = self.get_object()
        alert.is_acknowledged = True
        alert.acknowledged_at = timezone.now()
        alert.acknowledged_by = request.data.get('acknowledged_by', 'Unknown')
        alert.save()
        return Response({'status': 'Alert acknowledged'})
    
    @action(detail=False, methods=['get'])
    def unread(self, request):
        """Get unread alerts"""
        alerts = Alert.objects.filter(is_read=False).order_by('-created_at')
        serializer = AlertSerializer(alerts, many=True)
        return Response(serializer.data)


class LatestVitalsView(APIView):
    """Get latest vital readings for dashboard"""
    
    def get(self, request):
        patient_id = request.query_params.get('patient_id')
        
        if patient_id:
            try:
                patient = Patient.objects.get(patient_id=patient_id)
                latest_vitals = VitalReading.objects.filter(
                    patient=patient
                ).order_by('-timestamp').first()
                
                if latest_vitals:
                    return Response(VitalReadingSerializer(latest_vitals).data)
                else:
                    return Response({'message': 'No vital readings found'})
            except Patient.DoesNotExist:
                return Response({'error': 'Patient not found'}, 
                              status=status.HTTP_404_NOT_FOUND)
        else:
            # Return latest vitals for all patients
            latest_vitals = {}
            for patient in Patient.objects.filter(is_active=True):
                latest = VitalReading.objects.filter(
                    patient=patient
                ).order_by('-timestamp').first()
                if latest:
                    latest_vitals[patient.patient_id] = {
                        'patient_name': patient.full_name,
                        'vitals': VitalReadingSerializer(latest).data
                    }
            return Response(latest_vitals)


class SimulateSensorDataView(APIView):
    """Simulate sensor data for testing purposes and accept real sensor data"""
    
    def post(self, request):
        """Generate simulated sensor data or accept real sensor data"""
        patient_id = request.data.get('patient_id')
        if not patient_id:
            return Response({'error': 'patient_id required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            patient = Patient.objects.get(patient_id=patient_id)
        except Patient.DoesNotExist:
            return Response({'error': 'Patient not found'}, 
                          status=status.HTTP_404_NOT_FOUND)
        
        # Check if this is real sensor data or simulation
        if 'temperature' in request.data and 'pulse_rate' in request.data:
            # Real sensor data
            temperature = request.data.get('temperature')
            pulse_rate = request.data.get('pulse_rate')
            gas_level = request.data.get('gas_level')
            flame_detected = request.data.get('flame_detected', False)
            ultrasonic_distance = request.data.get('ultrasonic_distance')
            
            # Create vital reading from real sensor data
            vital_reading = VitalReading.objects.create(
                patient=patient,
                temperature=temperature,
                pulse_rate=pulse_rate,
                is_manual=False
            )
            
            # Create sensor readings for environmental sensors
            if gas_level is not None:
                gas_sensor_type, created = SensorType.objects.get_or_create(
                    name='GAS',
                    defaults={'unit': 'PPM', 'warning_threshold': 100, 'danger_threshold': 300}
                )
                SensorReading.objects.create(
                    sensor_type=gas_sensor_type,
                    value=gas_level,
                    timestamp=timezone.now()
                )
            
            if flame_detected:
                flame_sensor_type, created = SensorType.objects.get_or_create(
                    name='FLAME',
                    defaults={'unit': 'Boolean', 'warning_threshold': 1, 'danger_threshold': 1}
                )
                SensorReading.objects.create(
                    sensor_type=flame_sensor_type,
                    value=1 if flame_detected else 0,
                    timestamp=timezone.now()
                )
            
            if ultrasonic_distance is not None:
                ultrasonic_sensor_type, created = SensorType.objects.get_or_create(
                    name='ULTRASONIC',
                    defaults={'unit': 'cm', 'warning_threshold': 50, 'danger_threshold': 20}
                )
                SensorReading.objects.create(
                    sensor_type=ultrasonic_sensor_type,
                    value=ultrasonic_distance,
                    timestamp=timezone.now()
                )
            
            message = 'Real sensor data received successfully'
            
        else:
            # Generate simulated vital readings
            temperature = round(random.uniform(36.0, 37.5), 1)
            pulse_rate = random.randint(60, 100)
            blood_pressure_systolic = random.randint(110, 140)
            blood_pressure_diastolic = random.randint(70, 90)
            oxygen_saturation = round(random.uniform(95.0, 100.0), 1)
            
            vital_reading = VitalReading.objects.create(
                patient=patient,
                temperature=temperature,
                pulse_rate=pulse_rate,
                blood_pressure_systolic=blood_pressure_systolic,
                blood_pressure_diastolic=blood_pressure_diastolic,
                oxygen_saturation=oxygen_saturation,
                is_manual=False
            )
            
            message = 'Simulated data generated successfully'
        
        # Check for abnormal values and create alerts
        if vital_reading.temperature and (vital_reading.temperature > 37.2 or vital_reading.temperature < 36.1):
            Alert.objects.create(
                patient=patient,
                alert_type='VITAL',
                level='HIGH',
                title='Abnormal Temperature',
                message=f'Temperature reading: {vital_reading.temperature}°C is outside normal range (36.1-37.2°C)'
            )
        
        if vital_reading.pulse_rate and (vital_reading.pulse_rate > 100 or vital_reading.pulse_rate < 60):
            Alert.objects.create(
                patient=patient,
                alert_type='VITAL',
                level='MEDIUM',
                title='Abnormal Pulse Rate',
                message=f'Pulse rate: {vital_reading.pulse_rate} BPM is outside normal range (60-100 BPM)'
            )
        
        return Response({
            'message': message,
            'vital_reading': VitalReadingSerializer(vital_reading).data
        })
