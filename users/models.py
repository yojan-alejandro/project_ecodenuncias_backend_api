from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.utils import timezone

class User(AbstractUser):
    telefono = models.CharField(
        max_length=10,
        blank=True,
        null=True,
        validators=[RegexValidator(r'^\d{10}$', message='Número de teléfono de 10 dígitos')],
        help_text="Teléfono de contacto"
    )
    numero_identificacion = models.CharField(
        max_length=10,
        blank=False,
        null=False,
        unique=True,
        help_text="Número de cédula"
    )
    direccion = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text='Dirección de residencia'
    )
    is_active = models.BooleanField(default=True)
    roles = models.ManyToManyField('Rol', through='UsuarioRol', related_name='usuarios')

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
        ordering = ['first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def has_role(self, rol_nombre):
        return self.asignaciones.filter(
            rol__nombre_rol=rol_nombre,
            estado='activo'
        ).exists()


class Rol(models.Model):
    ROLES = (
        ('user', 'User'),
        ('admin', 'Admin'),
        ('funcionario', 'Funcionario'),
        ('jefe_funcionario', 'Jefe de Funcionario'),
    )

    nombre_rol = models.CharField(max_length=20, choices=ROLES, unique=True)
    descripcion_rol = models.CharField(max_length=50, blank=True)

    class Meta:
        verbose_name = "Rol"
        verbose_name_plural = "Roles"
        ordering = ['nombre_rol']

    def __str__(self):
        return self.nombre_rol


class UsuarioRol(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='asignaciones')
    rol = models.ForeignKey(Rol, on_delete=models.CASCADE, related_name='roles_usuario')
    fecha_asignacion = models.DateTimeField(default=timezone.now)
    ESTADO_CHOICES = (
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
    )
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='activo')

    class Meta:
        unique_together = ('usuario', 'rol')
        verbose_name = "Asignación de Rol"
        verbose_name_plural = "Asignaciones de Roles"

    def __str__(self):
        return f"{self.usuario.username} - {self.rol.nombre_rol} ({self.estado})"


class Funcionario(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil_funcionario')
    dependencia = models.ForeignKey('ubicacion.Dependencia', on_delete=models.PROTECT)

    class Meta:
        verbose_name = "Funcionario"
        verbose_name_plural = "Funcionarios"

    def __str__(self):
        return f"Funcionario: {self.usuario.get_full_name()}"


class JefeDependencia(models.Model):
    funcionario = models.OneToOneField(Funcionario, on_delete=models.CASCADE, related_name='jefe_de')
    dependencia = models.OneToOneField('ubicacion.Dependencia', on_delete=models.PROTECT)

    class Meta:
        verbose_name = "Jefe de Dependencia"
        verbose_name_plural = "Jefes de Dependencias"

    def __str__(self):
        return f"Jefe: {self.funcionario.usuario.get_full_name()}"