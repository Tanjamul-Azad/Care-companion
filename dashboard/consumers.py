import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import HealthLog
from patients.models import Patient


class DashboardConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.patient_id = self.scope['url_route']['kwargs']['patient_id']
        self.room_group_name = f'dashboard_{self.patient_id}'
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    # Receive message from WebSocket
    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message_type = text_data_json.get('type')
        
        if message_type == 'get_latest_data':
            # Send latest data to WebSocket
            latest_data = await self.get_latest_data()
            await self.send(text_data=json.dumps({
                'type': 'latest_data',
                'data': latest_data
            }))
    
    # Receive message from room group
    async def dashboard_update(self, event):
        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'type': 'dashboard_update',
            'data': event['data']
        }))
    
    @database_sync_to_async
    def get_latest_data(self):
        try:
            patient = Patient.objects.get(patient_id=self.patient_id)
            latest_log = HealthLog.objects.filter(patient=patient).order_by('-created_at').first()
            
            if latest_log:
                return {
                    'temperature': latest_log.temperature,
                    'pulse_rate': latest_log.pulse_rate,
                    'blood_pressure_systolic': latest_log.blood_pressure_systolic,
                    'blood_pressure_diastolic': latest_log.blood_pressure_diastolic,
                    'oxygen_saturation': latest_log.oxygen_saturation,
                    'timestamp': latest_log.created_at.isoformat(),
                }
            return None
        except Patient.DoesNotExist:
            return None
