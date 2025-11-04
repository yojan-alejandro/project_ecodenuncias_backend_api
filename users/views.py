from rest_framework import generics, permissions, serializers
from rest_framework_simplejwt.views import TokenObtainPairView
from django.shortcuts import get_object_or_404  
from .serializers import UserSerializer, CustomTokenObtainPairSerializer, UsuarioRolSerializer  
from .models import User, UsuarioRol, Rol
from .permissions import IsAdmin, IsFuncionario, IsJefeFuncionario
from rest_framework.permissions import OR

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = UserSerializer

    def perform_create(self, serializer):
        user = serializer.save()
        rol_usuario, created = Rol.objects.get_or_create(
            nombre_rol='usuario',
            defaults={'descripcion_rol': 'Usuario básico'}
        )
        UsuarioRol.objects.get_or_create(
            usuario=user,
            rol=rol_usuario,
            defaults={'estado': 'activo'}
        )

class LoginView(TokenObtainPairView):
    permission_classes = [permissions.AllowAny]
    serializer_class = CustomTokenObtainPairSerializer

class ProfileView(generics.RetrieveUpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user

class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdmin] 

class AssignRoleView(generics.CreateAPIView):
    serializer_class = UsuarioRolSerializer
    permission_classes = [IsAdmin] 

    def perform_create(self, serializer):
        user_id = self.request.data.get('usuario') or self.request.data.get('usuario_id')
        rol_id = self.request.data.get('rol') or self.request.data.get('rol_id')
        if not user_id or not rol_id:
            raise serializers.ValidationError("Faltan 'usuario' o 'rol' en el body.")
        user = get_object_or_404(User, id=user_id)
        rol = get_object_or_404(Rol, id=rol_id)
        asignacion, created = UsuarioRol.objects.get_or_create(
            usuario=user, rol=rol, defaults={'estado': 'activo'}
        )
        if not created:
            asignacion.estado = 'activo'
            asignacion.save()
        serializer.instance = asignacion

class DeactivateRoleView(generics.UpdateAPIView):
    queryset = UsuarioRol.objects.all()
    serializer_class = UsuarioRolSerializer
    permission_classes = [IsAdmin] 

    def perform_update(self, serializer):
        serializer.instance.estado = 'inactivo'
        serializer.instance.save()

class StaffListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [OR(IsFuncionario, IsJefeFuncionario)]

    def get_queryset(self):
        return User.objects.filter(
            asignaciones__rol__nombre_rol__in=['funcionario', 'jefe_funcionario'],
            asignaciones__estado='activo'
        ).distinct()