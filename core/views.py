from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login

from .models import Patient, LabOrder, LabTest, Branch


# ==========================================
# LOGIN
# ==========================================

def login_view(request):

    if request.method == "POST":

        print(request.POST)  # Solo para depuración

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # Redirección por rol
            if user.is_superuser:
                return redirect("/")

            elif user.groups.filter(name="Administrador").exists():
                return redirect("/")

            elif user.groups.filter(name="Recepción").exists():
                return redirect("/")

            elif user.groups.filter(name="Laboratorio").exists():
                return redirect("/")

            else:
                return redirect("/")

        return render(
            request,
            "registration/login.html",
            {
                "error": "Usuario o contraseña incorrectos."
            }
        )

    return render(request, "registration/login.html")


# ==========================================
# GRUPOS
# ==========================================

def user_in_group(user, group_name):
    return (
        user.is_authenticated
        and user.groups.filter(name=group_name).exists()
    )


# ==========================================
# DASHBOARD
# ==========================================

@login_required
def dashboard(request):

    user = request.user

    is_superuser = user.is_superuser
    is_admin = user_in_group(user, "Administrador")
    is_reception = user_in_group(user, "Recepción")
    is_lab = user_in_group(user, "Laboratorio")

    context = {

        # Roles
        "is_superuser": is_superuser,
        "is_admin": is_admin,
        "is_reception": is_reception,
        "is_lab": is_lab,

        # Contadores
        "patients_count": Patient.objects.count(),
        "orders_count": LabOrder.objects.count(),
        "tests_count": LabTest.objects.count(),
        "branches_count": Branch.objects.count(),

        # Listados completos (solo superusuario)
        "patients": Patient.objects.all() if is_superuser else [],
        "orders": LabOrder.objects.all() if is_superuser else [],
        "tests": LabTest.objects.all() if is_superuser else [],
        "branches": Branch.objects.all() if is_superuser else [],
    }

    return render(request, "core/dashboard.html", context)
    