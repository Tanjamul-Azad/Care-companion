from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'emergency-alerts', views.EmergencyAlertViewSet)
router.register(r'notification-settings', views.NotificationSettingsViewSet)
router.register(r'alert-logs', views.AlertLogViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('trigger-panic/', views.TriggerPanicAlertView.as_view(), name='trigger-panic'),
    path('acknowledge-alert/', views.AcknowledgeAlertView.as_view(), name='acknowledge-alert'),
    path('resolve-alert/', views.ResolveAlertView.as_view(), name='resolve-alert'),
]
