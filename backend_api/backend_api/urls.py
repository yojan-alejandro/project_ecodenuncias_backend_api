from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rutas de la API
    path('api/',include('users.urls'))
]
