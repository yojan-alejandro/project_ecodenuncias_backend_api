from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Rol, UsuarioRol

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username', 'email', 'first_name', 'last_name',
        'numero_identificacion', 'is_active', 'mostrar_roles'
    )
    list_filter = ['is_active']
    search_fields = ('username', 'email', 'numero_identificacion', 'telefono')

    def mostrar_roles(self, obj):
        roles = obj.asignaciones.filter(estado='activo').select_related('rol')
        return ", ".join([ur.rol.nombre_rol for ur in roles]) or "Sin rol"
    mostrar_roles.short_description = 'Roles'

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
    autocomplete_fields = ('usuario', 'rol')