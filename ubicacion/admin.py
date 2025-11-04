from django.contrib import admin
from .models import Territorial, Municipio, Oficina, Dependencia

@admin.register(Territorial)
class TerritorialAdmin(admin.ModelAdmin):
    list_display = ['nombre_territorial', 'descripcion_territorial']
    search_fields = ['nombre_territorial']

@admin.register(Municipio)
class MunicipioAdmin(admin.ModelAdmin):
    list_display = ['nombre_municipio', 'territorial']
    list_filter = ['territorial']
    search_fields = ['nombre_municipio']

@admin.register(Oficina)
class OficinaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'municipio']
    list_filter = ['municipio']
    search_fields = ['nombre']

@admin.register(Dependencia)
class DependenciaAdmin(admin.ModelAdmin):
    list_display = ['nombre_dependencia', 'oficina', 'correo_dependencia']
    list_filter = ['oficina']
    search_fields = ['nombre_dependencia']