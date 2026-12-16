from rest_framework.permissions import BasePermission

from apps.testapp.models import CustomUser


class IsModeratorOrAdmin(BasePermission):
    message = "Доступ разрешён только модераторам и администраторам."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role in (CustomUser.Role.MODERATOR, CustomUser.Role.ADMIN)
        )


class IsAdminOnly(BasePermission):
    message = "Доступ разрешён только администраторам."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == CustomUser.Role.ADMIN
        )


class IsUserOnly(BasePermission):
    message = "Доступ разрешён только обычным пользователям."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == CustomUser.Role.USER
        )
