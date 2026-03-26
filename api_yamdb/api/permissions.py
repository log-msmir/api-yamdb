from rest_framework import permissions


class IsAdminOrSuperUserOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view) -> bool:
        return bool(
            request.method == "GET"
            or (request.user and request.user.is_staff)
            or (request.user and request.user.is_superuser),
        )

# class IsAuthorOrModeratorOrAdmin(permissions.BasePermission):

#     def has_permission(self, request, view):
#         # Для создания отзыва нужна авторизация
#         if view.action == 'create':
#             return request.user and request.user.is_authenticated
#         return True

#     def has_object_permission(self, request, view, obj):
#         if request.method in permissions.SAFE_METHODS:
#             return True

#         return (
#             obj.user == request.user
#             or getattr(request.user, 'role', 'user') == 'moderator'
#             or getattr(request.user, 'role', 'user') == 'admin'
#             or request.user.is_superuser
#         )