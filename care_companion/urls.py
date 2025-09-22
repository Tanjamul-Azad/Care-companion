"""
URL configuration for care_companion project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('authentication.urls')),
    path('api/sensors/', include('sensors.urls')),
    path('api/patients/', include('patients.urls')),
    path('api/medications/', include('medications.urls')),
    path('api/alerts/', include('alerts.urls')),
    path('dashboard/', include('dashboard.urls')),
]

# Redirect root to login if not authenticated
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

def root_redirect(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    else:
        return redirect('login')

urlpatterns.insert(0, path('', root_redirect, name='root'))

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
