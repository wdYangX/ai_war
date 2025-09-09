from rest_framework.permissions import BasePermission


# Custom permission for checking user's role
class RoleRequired(BasePermission):
    def __init__(self, required_role):
        self.required_role = required_role

    def has_permission(self, request, view):
        user_roles = request.session.get('user_roles', [])
        return self.required_role in user_roles


# Custom permission for checking if user has a specific permission
class PermissionRequired(BasePermission):
    def __init__(self, required_permission):
        self.required_permission = required_permission

    def has_permission(self, request, view):
        user_permissions = request.session.get('user_permissions', [])
        return self.required_permission in user_permissions
