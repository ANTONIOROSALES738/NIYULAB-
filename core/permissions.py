from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from .models import Patient, LabOrder, LabOrderDetail


def create_roles():
    # Crear grupos
    admin_group, _ = Group.objects.get_or_create(name="ADMIN")
    reception_group, _ = Group.objects.get_or_create(name="RECEPCION")
    tech_group, _ = Group.objects.get_or_create(name="TECNICO")

    # Limpiar permisos (opcional para evitar duplicados)
    admin_group.permissions.clear()
    reception_group.permissions.clear()
    tech_group.permissions.clear()

    # =========================
    # PERMISOS BASE
    # =========================
    patient_ct = ContentType.objects.get_for_model(Patient)
    order_ct = ContentType.objects.get_for_model(LabOrder)
    detail_ct = ContentType.objects.get_for_model(LabOrderDetail)

    # ADMIN → todo
    admin_group.permissions.set(Permission.objects.all())

    # RECEPCIÓN → pacientes + órdenes (crear/ver)
    reception_perms = Permission.objects.filter(
        content_type__in=[patient_ct, order_ct]
    )
    reception_group.permissions.set(reception_perms)

    # TÉCNICO → solo detalles (resultados)
    tech_perms = Permission.objects.filter(
        content_type=detail_ct
    )
    tech_group.permissions.set(tech_perms)
    