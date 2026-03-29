from rest_framework import permissions


class IsModeratorOrAdminOrReadOnly(permissions.BasePermission):
    """Разрешение на доступ к объекту только для модератора или администратора."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return (
            obj.author == request.user
            or getattr(request.user, 'role', 'user') == 'moderator'
            or getattr(request.user, 'role', 'user') == 'admin'
            or request.user.is_superuser
        )


class IsAdmin(permissions.BasePermission):
    """Разрешение на доступ, если пользователь аутентифицирован и он админ."""

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and (request.user.is_admin() or request.user.is_superuser)
        )


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Разрешение на безопасный доступ всем. Изменение только админам.
    """

    def has_permission(self, request, view):
        return (
            request.method in permissions.SAFE_METHODS
            or (request.user.is_authenticated and (
                request.user.is_admin()) or request.user.is_superuser)
        )

    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view)
        # return (
        #     request.method in permissions.SAFE_METHODS
        #     or (request.user.is_authenticated and (
        #         request.user.is_admin()) or request.user.is_superuser)
        # )
