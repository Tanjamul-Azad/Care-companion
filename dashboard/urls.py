from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'health-logs', views.HealthLogViewSet)
router.register(r'dashboard-settings', views.DashboardSettingsViewSet)

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('api/overview/', views.DashboardOverviewView.as_view(), name='dashboard-overview'),
    path('api/vitals-chart/', views.VitalsChartView.as_view(), name='vitals-chart'),
    path('api/medication-reminders/', views.MedicationRemindersView.as_view(), name='medication-reminders'),
    path('api/alerts-summary/', views.AlertsSummaryView.as_view(), name='alerts-summary'),
    path('api/', include(router.urls)),
]
