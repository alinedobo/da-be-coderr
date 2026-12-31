from rest_framework.permissions import BasePermission
from rest_framework.permissions import SAFE_METHODS


class IsBusinessUser(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        else:
            return request.user.type == 'business'


class IsOfferCreator(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        else:
            return obj.user == request.user