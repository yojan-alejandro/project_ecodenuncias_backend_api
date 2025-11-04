from rest_framework import generics, permissions, serializers
from rest_framework_simplejwt.views import TokenObtainPairView
from django.shortcuts import get_object_or_404  
from .serializers import UserSerializer, CustomTokenObtainPairSerializer, UsuarioRolSerializer  
from .models import User, UsuarioRol, Rol
from .permissions import IsAdmin  

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = UserSerializer

class LoginView(TokenObtainPairView):
    permission_classes = [permissions.AllowAny]
    serializer_class = CustomTokenObtainPairSerializer

class ProfileView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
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
        user_id = self.request.data.get('usuario_id')
        rol_id = self.request.data.get('rol_id')
        if not user_id or not rol_id:
            raise serializers.ValidationError("Faltan usuario_id o rol_id en el body.")
        user = get_object_or_404(User, id=user_id)
        rol = get_object_or_404(Rol, id=rol_id)
        serializer.save(usuario=user, rol=rol, estado='activo')

class DeactivateRoleView(generics.UpdateAPIView):
    queryset = UsuarioRol.objects.all()
    serializer_class = UsuarioRolSerializer
    permission_classes = [IsAdmin]

class StaffListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        func_rol = Rol.objects.get(nombre_rol='funcionario')
        jefe_rol = Rol.objects.get(nombre_rol='jefe_funcionario')
        return User.objects.filter(
            roles__rol__in=[func_rol, jefe_rol],
            roles__estado='activo'
        ).distinct()