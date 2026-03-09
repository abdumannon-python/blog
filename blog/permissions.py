from rest_framework import permissions

class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Faqat muallif o'z postini tahrirlashi va o'chirishi mumkin
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions har kimga
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write permissions faqat muallifga
        return obj.author == request.user


class IsCommentAuthorOrReadOnly(permissions.BasePermission):
    """
    Faqat komment egasi o'z kommentini tahrirlashi va o'chirishi mumkin
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions har kimga
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write permissions faqat komment egasiga
        return obj.author == request.user
