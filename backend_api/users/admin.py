from django.contrib import admin
from django.contrib.auth.admin import UserAdmin  

from .models import User, Rol, UsuarioRol

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'numero_identificacion', 'is_active', 'roles_count')  
    list_filter = ['is_active']  
    search_fields = ('username', 'email', 'numero_identificacion')  

    def roles_count(self, obj):
        return obj.roles.count()  
    roles_count.short_description = 'Número de roles'

    fieldsets = UserAdmin.fieldsets + (  
        ('Información Personalizada', {
            'fields': ('telefono', 'numero_identificacion', 'direccion')
        }),
    )

@admin.register(Rol)
class RolAdmin(admin.ModelAdmin):
    list_display = ('nombre_rol', 'descripcion_rol')
    search_fields = ('nombre_rol',)

@admin.register(UsuarioRol)
class UsuarioRolAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'rol', 'estado', 'fecha_asignacion')
    list_filter = ('estado', 'rol', 'fecha_asignacion')
    search_fields = ('usuario__username', 'rol__nombre_rol')