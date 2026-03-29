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


class IsModeratorOrAdminOrReadOnly2(permissions.BasePermission):
    """Разрешение на доступ к объекту только для модератора или администратора."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return (
            getattr(request.user, 'role', 'user') == 'moderator'
            or getattr(request.user, 'role', 'user') == 'admin'
            or request.user.is_superuser
        )


class IsAdmin(permissions.BasePermission):
    """Разрешение на доступ, если пользователь аутентифицирован и он админ."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.is_admin


class IsAdminOrReadOnly(permissions.BasePermission):
    """Разрешение на доступ, если пользователь аутентифицирован и он админ."""

    def has_permission(self, request, view):
        # return True
        
        if request.method in permissions.SAFE_METHODS:
            return True

        return request.user.is_authenticated and request.user.is_admin()


class IsAdminOrReadOnly2(permissions.BasePermission):

    def has_permission(self, request, view):
        return (
            request.method in permissions.SAFE_METHODS
            # or request.user.is_authenticated and request.user.is_admin()
            or getattr(request.user, 'role', 'user') == 'admin'
            # or getattr(request.user, 'role', 'user') == 'moderator'
            
        )

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return (
            # request.user.is_authenticated and request.user.is_admin()
            getattr(request.user, 'role', 'user') == 'admin'
        )
