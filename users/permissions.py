from rest_framework.permissions import BasePermission

class HasRole(BasePermission):
    required_role = None

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if self.required_role is None:
            return True  
        return request.user.has_role(self.required_role)

class IsUser(HasRole):
    required_role = 'user'

class IsFuncionario(HasRole):
    required_role = 'funcionario'

class IsJefeFuncionario(HasRole):
    required_role = 'jefe_funcionario'

class IsAdmin(HasRole):
    required_role = 'admin'


class IsStaff(BasePermission):
    def has_permission(self, request, view):
        return (
            IsFuncionario().has_permission(request, view)
            or IsJefeFuncionario().has_permission(request, view)
        )