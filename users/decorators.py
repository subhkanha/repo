from django.shortcuts import redirect
from django.core.exceptions import PermissionDenied

def role_required(allowed_roles=[]):
    def decorator(view_func):
        def wrap(request, *args, **kwargs):
            # Check if user is logged in and has the right role
            if request.user.is_authenticated and request.user.role in allowed_roles:
                return view_func(request, *args, **kwargs)
            else:
                # You can redirect to home or show an error
                return redirect('home')
        return wrap
    return decorator