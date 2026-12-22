from rest_framework.permissions import BasePermission
from rest_framework.permissions import SAFE_METHODS


class IsProfileUser(BasePermission):
    """Permission that restrict the action to the profile owner."""
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        else:
            return obj == request.user
