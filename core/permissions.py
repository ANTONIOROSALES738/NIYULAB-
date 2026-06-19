def user_in_group(user, group_name):
    return user.groups.filter(name=group_name).exists()


def is_admin(user):
    return user_in_group(user, "Administrador")


def is_reception(user):
    return user_in_group(user, "Recepción")


def is_lab(user):
    return user_in_group(user, "Laboratorio")   

from django.http import HttpResponseForbidden
from functools import wraps

def reception_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not is_reception(request.user):
            return HttpResponseForbidden("Acceso denegado")
        return view_func(request, *args, **kwargs)
    return wrapper 
    