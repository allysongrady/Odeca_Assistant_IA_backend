from rest_framework.permissions import BasePermission


class IsAssistantUser(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
        )
        