from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "admin"

class IsHost(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "host"

class IsGuest(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "guest"

class IsOwnerOrAdmin(BasePermission):
    """
    Разрешает редактировать объект только владельцу или админу
    """
    def has_object_permission(self, request, view, obj):
        return request.user.role == "admin" or obj.owner == request.user

