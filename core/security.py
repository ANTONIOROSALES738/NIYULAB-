from django.http import HttpResponseForbidden
from functools import wraps


# =========================
# 🔐 VERIFICACIÓN DE ROLES
# =========================
def user_in_group(user, group_name):
    return user.is_authenticated and user.groups.filter(name=group_name).exists()


def is_admin(user):
    return user_in_group(user, "ADMIN")


def is_reception(user):
    return user_in_group(user, "RECEPCION")


def is_lab(user):
    return user_in_group(user, "TECNICO")


# =========================
# 🚫 DECORADORES
# =========================
def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not is_admin(request.user):
            return HttpResponseForbidden("Acceso denegado: ADMIN requerido")
        return view_func(request, *args, **kwargs)
    return wrapper


def reception_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not is_reception(request.user):
            return HttpResponseForbidden("Acceso denegado: RECEPCION requerida")
        return view_func(request, *args, **kwargs)
    return wrapper


def lab_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not is_lab(request.user):
            return HttpResponseForbidden("Acceso denegado: TECNICO requerido")
        return view_func(request, *args, **kwargs)
    return wrapper
    