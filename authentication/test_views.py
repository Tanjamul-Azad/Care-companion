from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.models import User
from patients.models import Patient

def test_users(request):
    """Test view to check if users are being created"""
    users = User.objects.all()
    patients = Patient.objects.all()
    
    data = {
        'users': [
            {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_active': user.is_active,
                'date_joined': user.date_joined.isoformat(),
            }
            for user in users
        ],
        'patients': [
            {
                'id': patient.id,
                'patient_id': patient.patient_id,
                'first_name': patient.first_name,
                'last_name': patient.last_name,
                'user_id': patient.user.id,
                'created_at': patient.created_at.isoformat(),
            }
            for patient in patients
        ]
    }
    
    return JsonResponse(data, safe=False)
