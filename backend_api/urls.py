# backend_api/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.urls')),
    path('api/ubicacion/', include('ubicacion.urls')),
    # path('api/requirements/', include('requirements.urls')),
    # path('api/seguimientos/', include('seguimientos.urls')),
    # path('api/responses/', include('responses.urls')),
    # path('api/multimedia/', include('multimedia.urls')),
    # path('api/notifications/', include('notifications.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)