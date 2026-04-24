from rest_framework.permissions import BasePermission


class IsCompanyUser(BasePermission):
    """
    Allow access only to users with the 'company' role.
    Works with MicroserviceJWTAuthentication which sets user._role.
    """
    message = "Only company accounts can perform this action."

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return getattr(request.user, '_role', 'student') == 'company'


class IsCompanyOrReadOnly(BasePermission):
    """
    Allow read-only access to anyone, but write access only to company users.
    """
    message = "Only company accounts can create or modify this resource."

    def has_permission(self, request, view):
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True
        if not request.user or not request.user.is_authenticated:
            return False
        return getattr(request.user, '_role', 'student') == 'company'
