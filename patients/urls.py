from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'patients', views.PatientViewSet)
router.register(r'caregivers', views.CaregiverViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('db-access/', views.db_access_view, name='db_access'),
]
