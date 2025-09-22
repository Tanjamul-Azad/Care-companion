from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'medications', views.MedicationViewSet)
router.register(r'patient-medications', views.PatientMedicationViewSet)
router.register(r'reminders', views.MedicationReminderViewSet)
router.register(r'compartments', views.MedicationCompartmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('schedule-reminders/', views.ScheduleRemindersView.as_view(), name='schedule-reminders'),
    path('today-reminders/', views.TodayRemindersView.as_view(), name='today-reminders'),
    path('mark-taken/', views.MarkMedicationTakenView.as_view(), name='mark-taken'),
]
