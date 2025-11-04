from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import User, Rol, UsuarioRol

class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = ['id', 'nombre_rol', 'descripcion_rol']
        read_only_fields = ['id']

class UsuarioRolSerializer(serializers.ModelSerializer):
    rol = RolSerializer(read_only=True)

    class Meta:
        model = UsuarioRol
        fields = ['id', 'rol', 'fecha_asignacion', 'estado']
        read_only_fields = ['fecha_asignacion']

class UserSerializer(serializers.ModelSerializer):
    roles = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id', 'username', 'first_name', 'last_name', 'email',
            'password', 'telefono', 'numero_identificacion',
            'direccion', 'is_active', 'roles'
        ]
        extra_kwargs = {
            'password': {'write_only': True},
            'is_active': {'read_only': True},
        }

    def get_roles(self, obj):
        return UsuarioRolSerializer(
            obj.asignaciones.filter(estado='activo'),
            many=True
        ).data

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        rol_usuario, _ = Rol.objects.get_or_create(nombre_rol='user', defaults={'descripcion_rol': 'Usuario'})
        UsuarioRol.objects.get_or_create(usuario=user, rol=rol_usuario, defaults={'estado': 'activo'})
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        if password:
            instance.set_password(password)
        return super().update(instance, validated_data)

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['username'] = user.username
        token['email'] = user.email
        token['roles'] = [ur.rol.nombre_rol for ur in user.asignaciones.filter(estado='activo')]
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        user = self.user
        data['user'] = {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'roles': [ur.rol.nombre_rol for ur in user.asignaciones.filter(estado='activo')]
        }
        return data