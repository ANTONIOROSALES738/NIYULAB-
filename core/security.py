from django.http import HttpResponseForbidden
from functools import wraps


# ==============================
# 🔐 VERIFICACIÓN BASE
# ==============================

def user_in_group(user, group_name):
    return user.groups.filter(name=group_name).exists()


# ==============================
# 👥 ROLES DEL SISTEMA
# ==============================

def is_admin(user):
    return user_in_group(user, "Administrador")


def is_reception(user):
    return user_in_group(user, "Recepción")


def is_lab(user):
    return user_in_group(user, "Laboratorio")


# ==============================
# 🚪 DECORADORES DE ACCESO
# ==============================

def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not is_admin(request.user):
            return HttpResponseForbidden("Acceso solo para administradores")
        return view_func(request, *args, **kwargs)
    return wrapper


def reception_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not (is_reception(request.user) or is_admin(request.user)):
            return HttpResponseForbidden("Acceso solo para recepción")
        return view_func(request, *args, **kwargs)
    return wrapper


def lab_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not (is_lab(request.user) or is_admin(request.user)):
            return HttpResponseForbidden("Acceso solo para laboratorio")
        return view_func(request, *args, **kwargs)
    return wrapper


# ==============================
# 🔁 REDIRECCIÓN POR ROL
# ==============================

def get_dashboard_redirect(user):
    if is_admin(user):
        return "/admin/"
    elif is_reception(user):
        return "/recepcion/"
    elif is_lab(user):
        return "/laboratorio/"
    else:
        return "/admin/"
        