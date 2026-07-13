from django.core.exceptions import PermissionDenied

def role_required(roles):
    def decorator(views_func):
        def wrapper(request, *args, **kwargs):
            if request.user.role in roles:
                return views_func(request, *args, **kwargs)
            raise PermissionDenied
        return wrapper
    return decorator
