from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'readings', views.SensorReadingViewSet)
router.register(r'vitals', views.VitalReadingViewSet)
router.register(r'alerts', views.AlertViewSet)
router.register(r'sensor-types', views.SensorTypeViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('latest-vitals/', views.LatestVitalsView.as_view(), name='latest-vitals'),
    path('simulate-data/', views.SimulateSensorDataView.as_view(), name='simulate-data'),
]
