from rest_framework import permissions


class IsCommentAuthorOrPostOwner(permissions.BasePermission):

    def has_object_permission(self, request, view, obj):

        if request.method in permissions.SAFE_METHODS:
            return True
        if request.method == "DELETE":
            return obj.author == request.user or obj.post.author == request.user
        return obj.author == request.user

